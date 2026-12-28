
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime
import html

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="SurveyLens | Developer Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
SKILLME_DIR = BASE_DIR.parent

TASK2_DIR = SKILLME_DIR / "Task 2"
TASK3_DIR = SKILLME_DIR / "Task 3"

MAIN_DATA = TASK2_DIR / "stackoverflow_cleaned.csv"

# =====================================================
# 3. THEME AND CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0B1220;
    color: #EAF0FF;
}

[data-testid="stSidebar"] {
    background: #111B30;
    border-right: 1px solid #283957;
}

[data-testid="stSidebar"] * {
    color: #E6EDFF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

.hero {
    background: linear-gradient(120deg, #192D50, #433079);
    border: 1px solid #59659B;
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 25px;
}

.hero-label {
    color: #C4B5FD;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
    margin: 12px 0;
}

.hero p {
    color: #D7DDF8;
    font-size: 15px;
}

.metric-card {
    background: linear-gradient(145deg, #182744, #213454);
    border: 1px solid #3A4D70;
    padding: 20px;
    border-radius: 16px;
    min-height: 115px;
}

.metric-label {
    color: #B8C7E8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.metric-value {
    color: #FFFFFF;
    font-size: 29px;
    font-weight: 800;
    margin-top: 10px;
}

.section-heading {
    color: #F1F5FF;
    font-size: 21px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

.insight-card {
    background: #192943;
    border: 1px solid #354C70;
    border-left: 4px solid #9A83F7;
    border-radius: 12px;
    padding: 16px;
    margin: 10px 0;
    color: #EDF2FF;
}

.info-text {
    color: #AABAD6;
    font-size: 13px;
}

.stButton button, .stDownloadButton button {
    border-radius: 10px;
    font-weight: 600;
}

div[data-testid="stPlotlyChart"] {
    background: white;
    border-radius: 14px;
    padding: 8px;
    border: 1px solid #E5EAF2;
}

[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
}

h1, h2, h3 {
    color: #F1F5FF;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# 4. LOAD MAIN DATASET
# =====================================================

@st.cache_data
def load_data(path):
    return pd.read_csv(path, low_memory=False)

if not MAIN_DATA.exists():
    st.error(f"Dataset not found: {MAIN_DATA}")
    st.stop()

df = load_data(str(MAIN_DATA))

# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

def metric_card(label, value):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{html.escape(str(label))}</div>
        <div class="metric-value">{html.escape(str(value))}</div>
    </div>
    """, unsafe_allow_html=True)


def section(title):
    st.markdown(
        f'<div class="section-heading">{html.escape(title)}</div>',
        unsafe_allow_html=True
    )


def insight_card(message):
    st.markdown(
        f'<div class="insight-card">{html.escape(str(message))}</div>',
        unsafe_allow_html=True
    )


def available(column):
    return column in df.columns


def category_counts(data, column, limit=15):
    counts = (
        data[column]
        .dropna()
        .astype(str)
        .value_counts()
        .head(limit)
        .reset_index()
    )
    counts.columns = [column, "Respondents"]
    return counts


def bar_chart(data, column, title, limit=15):
    if column not in data.columns:
        st.info(f"{column} is unavailable.")
        return

    counts = category_counts(data, column, limit)

    if counts.empty:
        st.info("No usable values are available.")
        return

    fig = px.bar(
        counts,
        x="Respondents",
        y=column,
        orientation="h",
        title=title,
        color="Respondents",
        color_continuous_scale=["#B9C6FF", "#7184F4", "#5145C5"],
        template="plotly_white",
        text="Respondents"
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(
        height=420,
        font=dict(color="#26334D", family="Arial"),
        title_font=dict(size=18, color="#172554"),
        yaxis=dict(categoryorder="total ascending", title=None),
        xaxis=dict(title="Respondents", gridcolor="#E8ECF4"),
        paper_bgcolor="white",
        plot_bgcolor="white",
        coloraxis_showscale=False,
        margin=dict(l=15, r=35, t=65, b=35)
    )

    st.plotly_chart(fig, width="stretch")


def pie_chart(data, column, title):
    if column not in data.columns:
        st.info(f"{column} is unavailable.")
        return

    counts = category_counts(data, column, 10)

    if counts.empty:
        st.info("No usable values are available.")
        return

    fig = px.pie(
        counts,
        names=column,
        values="Respondents",
        hole=0.55,
        title=title,
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig.update_layout(
        template="plotly_white",
        height=420,
        paper_bgcolor="white",
        font=dict(color="#26334D"),
        title_font=dict(color="#172554", size=18)
    )

    st.plotly_chart(fig, width="stretch")


def get_insights(data):
    results = []

    results.append(
        f"The dataset contains {len(data):,} records "
        f"and {len(data.columns):,} variables."
    )

    for col in ["Country", "Employment", "RemoteWork",
                "EdLevel", "Age", "DevType"]:

        if col in data.columns:
            counts = data[col].dropna().astype(str).value_counts()

            if not counts.empty:
                results.append(
                    f"{col}: {counts.index[0]} is the most "
                    f"frequent recorded category "
                    f"({counts.iloc[0]:,} responses)."
                )

    missing = int(data.isnull().sum().sum())

    results.append(
        f"The dataset contains {missing:,} missing cells."
    )

    return results


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

pages = [
    "Executive Overview",
    "Global Explorer",
    "Country Comparison Studio",
    "People Analytics",
    "Technology Intelligence",
    "AI Intelligence",
    "AI Adoption Analytics",
    "Developer Behaviour",
    "Correlation Explorer",
    "Automated Insights",
    "Advanced Insights Engine",
    "Report Studio",
    "Data Laboratory"
]

with st.sidebar:

    st.markdown("# 📊 SurveyLens")
    st.caption("DEVELOPER INTELLIGENCE PLATFORM")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        pages
    )

    st.divider()

    st.markdown("### DATASET STATUS")
    st.success("Main dataset connected")

    st.caption(f"{len(df):,} records")
    st.caption(f"{len(df.columns):,} variables")

    st.divider()

    st.caption("Stack Overflow Developer Survey 2025")
    st.caption("SurveyLens | Task 4")

    st.divider()

    st.markdown("### 🌍 Global Filters")

    if "Country" in df.columns:
        global_countries = sorted(
            df["Country"].dropna().astype(str).unique().tolist()
        )

        selected_countries = st.multiselect(
            "Select Countries",
            global_countries,
            key="global_countries"
        )
    else:
        selected_countries = []

    if "Employment" in df.columns:
        global_employment = sorted(
            df["Employment"].dropna().astype(str).unique().tolist()
        )

        selected_employment = st.multiselect(
            "Select Employment",
            global_employment,
            key="global_employment"
        )
    else:
        selected_employment = []

    if "RemoteWork" in df.columns:
        global_remote = sorted(
            df["RemoteWork"].dropna().astype(str).unique().tolist()
        )

        selected_remote = st.multiselect(
            "Select Remote Work",
            global_remote,
            key="global_remote"
        )
    else:
        selected_remote = []


# END OF SIDEBAR
# (Your selected_remote code ends here)


# GLOBAL FILTERED DATASET
global_df = df.copy()

if selected_countries:
    global_df = global_df[
        global_df["Country"].astype(str).isin(selected_countries)
    ]

if selected_employment:
    global_df = global_df[
        global_df["Employment"].astype(str).isin(selected_employment)
    ]

if selected_remote:
    global_df = global_df[
        global_df["RemoteWork"].astype(str).isin(selected_remote)
    ]

# =====================================================
# 7. EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">GLOBAL DEVELOPER DATA INTELLIGENCE</div>
        <h1>Understand the Developer Ecosystem.</h1>
        <p>
        Explore global developer demographics, employment,
        technologies, experience and AI-related survey responses.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section("Platform Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL RESPONDENTS", f"{len(df):,}")

    with c2:
        metric_card("TOTAL VARIABLES", f"{len(df.columns):,}")

    with c3:
        metric_card(
            "COUNTRIES",
            f"{df['Country'].nunique():,}"
            if available("Country") else "N/A"
        )

    with c4:
        metric_card(
            "MISSING CELLS",
            f"{df.isnull().sum().sum():,}"
        )

    section("Developer Ecosystem")

    left, right = st.columns(2)

    with left:
        bar_chart(df, "Employment", "Employment Distribution")

    with right:
        bar_chart(df, "RemoteWork", "Remote Work Patterns")

    left, right = st.columns(2)

    with left:
        bar_chart(df, "Age", "Developer Age Groups")

    with right:
        bar_chart(df, "EdLevel", "Education Distribution")

    section("Key Survey Observations")

    for item in get_insights(df)[:5]:
        insight_card(item)


# =====================================================
# 8. GLOBAL EXPLORER
# =====================================================


elif page == "Global Explorer":

    st.title("🌍 Global Developer Intelligence")
    st.caption("Explore respondent distribution across countries.")

    st.info(
        f"Showing {len(global_df):,} records after global filters."
    )

    if global_df.empty:
        st.warning("No records match your selected filters.")

    elif "Country" not in global_df.columns:
        st.warning("Country column is unavailable.")

    else:

        country_counts = (
            global_df["Country"]
            .dropna()
            .value_counts()
            .reset_index()
        )

        country_counts.columns = ["Country", "Respondents"]

        fig = px.choropleth(
            country_counts,
            locations="Country",
            locationmode="country names",
            color="Respondents",
            hover_name="Country",
            color_continuous_scale="Viridis",
            title="Global Survey Respondent Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=600,
            paper_bgcolor="white",
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type="natural earth"
            )
        )

        st.plotly_chart(fig, use_container_width=True)

        section("Country Comparison")

        top_countries = country_counts.head(20)

        st.dataframe(
            top_countries,
            use_container_width=True,
            hide_index=True
        )

        selected_country = st.selectbox(
            "Explore a country",
            country_counts["Country"].tolist()
        )

        country_df = global_df[
            global_df["Country"] == selected_country
        ]

        a, b, c = st.columns(3)

        a.metric("Respondents", f"{len(country_df):,}")

        b.metric(
            "Employment Categories",
            country_df["Employment"].nunique()
            if "Employment" in country_df.columns else "N/A"
        )

        c.metric(
            "Developer Roles",
            country_df["DevType"].nunique()
            if "DevType" in country_df.columns else "N/A"
        )

        if "Employment" in country_df.columns:
            bar_chart(
                country_df,
                "Employment",
                f"Employment in {selected_country}"
            )



# =====================================================
# 9. PEOPLE ANALYTICS
# =====================================================


elif page == "People Analytics":

    st.title("👥 People Analytics")
    st.write("Explore developer demographics, education, employment and work preferences.")
    st.divider()

    if global_df.empty:
        st.warning("No records match your selected global filters.")

    else:
        st.info(
            f"Analyzing {len(global_df):,} filtered survey responses."
        )

        # --------------------------------
        # 1. PEOPLE OVERVIEW
        # --------------------------------

        st.subheader("📊 People Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Respondents", f"{len(global_df):,}")

        c2.metric(
            "Countries",
            global_df["Country"].nunique()
            if "Country" in global_df.columns else "N/A"
        )

        c3.metric(
            "Employment Categories",
            global_df["Employment"].nunique()
            if "Employment" in global_df.columns else "N/A"
        )

        c4.metric(
            "Age Groups",
            global_df["Age"].nunique()
            if "Age" in global_df.columns else "N/A"
        )

        st.divider()

        # --------------------------------
        # 2. AGE DISTRIBUTION
        # --------------------------------

        if "Age" in global_df.columns:

            st.subheader("🎂 Developer Age Distribution")

            age_counts = (
                global_df["Age"]
                .dropna()
                .value_counts()
                .reset_index()
            )

            age_counts.columns = ["Age Group", "Respondents"]

            st.plotly_chart(
                px.bar(
                    age_counts,
                    x="Age Group",
                    y="Respondents",
                    color="Respondents",
                    title="Developer Age Distribution",
                    template="plotly_white"
                ),
                use_container_width=True
            )

        st.divider()

        # --------------------------------
        # 3. EDUCATION ANALYSIS
        # --------------------------------

        if "EdLevel" in global_df.columns:

            st.subheader("🎓 Education Background")

            education_counts = (
                global_df["EdLevel"]
                .dropna()
                .value_counts()
                .reset_index()
            )

            education_counts.columns = [
                "Education Level",
                "Respondents"
            ]

            st.plotly_chart(
                px.bar(
                    education_counts,
                    x="Respondents",
                    y="Education Level",
                    orientation="h",
                    color="Respondents",
                    title="Education Level Distribution",
                    template="plotly_white"
                ),
                use_container_width=True
            )

        st.divider()

        # --------------------------------
        # 4. EMPLOYMENT ANALYSIS
        # --------------------------------

        if "Employment" in global_df.columns:

            st.subheader("💼 Employment Analysis")

            employment_counts = (
                global_df["Employment"]
                .dropna()
                .value_counts()
                .reset_index()
            )

            employment_counts.columns = [
                "Employment Type",
                "Respondents"
            ]

            st.plotly_chart(
                px.pie(
                    employment_counts,
                    names="Employment Type",
                    values="Respondents",
                    title="Employment Distribution",
                    hole=0.45
                ),
                use_container_width=True
            )

        st.divider()

        # --------------------------------
        # 5. REMOTE WORK ANALYSIS
        # --------------------------------

        if "RemoteWork" in global_df.columns:

            st.subheader("🏠 Work Preferences")

            remote_counts = (
                global_df["RemoteWork"]
                .dropna()
                .value_counts()
                .reset_index()
            )

            remote_counts.columns = [
                "Work Arrangement",
                "Respondents"
            ]

            st.plotly_chart(
                px.bar(
                    remote_counts,
                    x="Work Arrangement",
                    y="Respondents",
                    color="Respondents",
                    title="Remote Work Preferences",
                    template="plotly_white"
                ),
                use_container_width=True
            )

        st.divider()

        # --------------------------------
        # 6. DOWNLOAD PEOPLE ANALYTICS
        # --------------------------------

        st.subheader("📥 Export People Analytics")

        people_report = global_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download People Analytics Dataset",
            data=people_report,
            file_name="SurveyLens_People_Analytics.csv",
            mime="text/csv"
        )


# =====================================================
# 10. TECHNOLOGY INTELLIGENCE
# =====================================================


elif page == "Technology Intelligence":

    st.title("💻 Technology Intelligence")
    st.write("Explore programming language popularity, technology diversity and developer preferences.")
    st.divider()

    if df.empty:
        st.warning("No records match your selected filters.")

    elif "LanguageHaveWorkedWith" not in df.columns:
        st.warning("Programming language data is unavailable.")

    else:

        # Extract programming languages
        language_data = (
            df["LanguageHaveWorkedWith"]
            .dropna()
            .astype(str)
            .str.split(";")
            .explode()
            .str.strip()
        )

        language_data = language_data[language_data != ""]

        language_counts = (
            language_data
            .value_counts()
            .reset_index()
        )

        language_counts.columns = ["Language", "Respondents"]

        # --------------------------------
        # 1. TECHNOLOGY OVERVIEW
        # --------------------------------

        st.subheader("📊 Technology Overview")

        total_languages = language_counts["Language"].nunique()
        top_language = language_counts.iloc[0]["Language"]
        total_mentions = int(language_counts["Respondents"].sum())

        c1, c2, c3 = st.columns(3)

        c1.metric("Unique Languages", f"{total_languages:,}")
        c2.metric("Most Reported Language", top_language)
        c3.metric("Total Language Mentions", f"{total_mentions:,}")

        st.divider()

        # --------------------------------
        # 2. TOP PROGRAMMING LANGUAGES
        # --------------------------------

        st.subheader("🏆 Top Programming Languages")

        top_n = st.slider(
            "Number of languages to display",
            min_value=5,
            max_value=min(30, len(language_counts)),
            value=min(15, len(language_counts))
        )

        top_languages = language_counts.head(top_n)

        st.plotly_chart(
            px.bar(
                top_languages.sort_values("Respondents"),
                x="Respondents",
                y="Language",
                orientation="h",
                color="Respondents",
                title="Most Reported Programming Languages",
                template="plotly_white",
                color_continuous_scale="Purples"
            ),
            use_container_width=True
        )

        st.divider()

        # --------------------------------
        # 3. LANGUAGE DISTRIBUTION
        # --------------------------------

        st.subheader("📈 Language Share")

        st.plotly_chart(
            px.pie(
                top_languages,
                names="Language",
                values="Respondents",
                hole=0.5,
                title="Top Language Mentions"
            ),
            use_container_width=True
        )

        st.caption(
            "Language mentions may overlap because respondents can select multiple languages."
        )

        st.divider()

        # --------------------------------
        # 4. LANGUAGE COMPARISON
        # --------------------------------

        st.subheader("🔎 Compare Programming Languages")

        selected_languages = st.multiselect(
            "Choose languages to compare",
            language_counts["Language"].tolist(),
            default=language_counts["Language"].head(
                min(3, len(language_counts))
            ).tolist()
        )

        comparison = language_counts[
            language_counts["Language"].isin(selected_languages)
        ]

        if not comparison.empty:

            st.dataframe(
                comparison,
                use_container_width=True
            )

            st.plotly_chart(
                px.bar(
                    comparison,
                    x="Language",
                    y="Respondents",
                    color="Language",
                    title="Selected Language Comparison",
                    template="plotly_white"
                ),
                use_container_width=True
            )

        st.divider()

        # --------------------------------
        # 5. DEVELOPER LANGUAGE DIVERSITY
        # --------------------------------

        st.subheader("🧠 Developer Language Diversity")

        diversity = (
            df["LanguageHaveWorkedWith"]
            .dropna()
            .astype(str)
            .apply(
                lambda x: len([
                    item.strip()
                    for item in x.split(";")
                    if item.strip()
                ])
            )
        )

        diversity_df = pd.DataFrame({
            "Languages Reported": diversity
        })

        st.metric(
            "Average Languages Reported",
            f"{diversity.mean():.2f}"
        )

        st.plotly_chart(
            px.histogram(
                diversity_df,
                x="Languages Reported",
                nbins=20,
                title="Distribution of Languages Reported Per Respondent",
                template="plotly_white"
            ),
            use_container_width=True
        )

        st.divider()

        # --------------------------------
        # 6. EXPORT REPORT
        # --------------------------------

        st.subheader("📥 Export Technology Report")

        st.download_button(
            "⬇️ Download Language Analysis",
            data=language_counts.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="SurveyLens_Technology_Analysis.csv",
            mime="text/csv"
        )


# =====================================================
# 11. AI INTELLIGENCE
# =====================================================

elif page == "AI Intelligence":

    st.title("🤖 AI Adoption Intelligence")
    st.caption("Explore AI-related questions in the developer survey.")

    ai_columns = [
        col for col in df.columns
        if "AI" in col.upper()
    ]

    if not ai_columns:
        st.warning(
            "No AI-related columns were detected in the dataset."
        )

    else:

        st.metric("Available AI Variables", len(ai_columns))

        selected_ai = st.selectbox(
            "Select an AI survey variable",
            ai_columns
        )

        section("Response Distribution")

        bar_chart(
            df,
            selected_ai,
            f"Responses: {selected_ai}",
            limit=15
        )

        section("Explore AI Responses")

        st.dataframe(
            df[selected_ai]
            .value_counts(dropna=False)
            .rename_axis("Response")
            .reset_index(name="Count"),
            width="stretch"
        )

        if "Age" in df.columns:

            section("AI Responses Across Age Groups")

            ai_comparison = st.selectbox(
                "Select comparison variable",
                ["Age"]
                + (["Employment"] if "Employment" in df.columns else [])
            )

            comparison = (
                df.groupby(
                    ai_comparison,
                    dropna=False
                )[selected_ai]
                .count()
                .reset_index(name="Responses")
            )

            fig = px.bar(
                comparison,
                x=ai_comparison,
                y="Responses",
                title="AI Responses by Selected Group",
                color="Responses",
                template="plotly_white"
            )

            fig.update_layout(
                paper_bgcolor="white",
                plot_bgcolor="white",
                height=420
            )

            st.plotly_chart(fig, width="stretch")

        st.info(
            "AI-related variables are explored individually. "
            "Interpretation depends on the original survey question."
        )


# =====================================================
# 12. DEVELOPER BEHAVIOUR
# =====================================================

elif page == "Developer Behaviour":

    st.title("📈 Developer Behaviour Analytics")

    numeric_df = df.select_dtypes(include=np.number)

    section("Correlation Analysis")

    if numeric_df.shape[1] >= 2:

        corr = numeric_df.corr()

        fig = px.imshow(
            corr,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Numeric Variable Correlation Heatmap"
        )

        fig.update_layout(
            template="plotly_white",
            height=650,
            paper_bgcolor="white"
        )

        st.plotly_chart(fig, width="stretch")

        st.caption(
            "Correlation measures association, not causation. "
            "Only numeric columns are included."
        )

    else:
        st.info("Not enough numeric variables for correlation analysis.")

    section("Compare Two Survey Variables")

    categorical_cols = [
        col for col in df.columns
        if df[col].nunique(dropna=True) <= 50
        and df[col].nunique(dropna=True) > 1
    ]

    if len(categorical_cols) >= 2:

        c1, c2 = st.columns(2)

        with c1:
            first = st.selectbox(
                "First variable",
                categorical_cols,
                index=0
            )

        with c2:
            second = st.selectbox(
                "Second variable",
                categorical_cols,
                index=min(1, len(categorical_cols)-1)
            )

        if first != second:

            cross = pd.crosstab(
                df[first],
                df[second]
            )

            fig = px.imshow(
                cross,
                text_auto=True,
                aspect="auto",
                color_continuous_scale="Purples",
                title=f"{first} vs {second}"
            )

            fig.update_layout(
                template="plotly_white",
                height=550,
                paper_bgcolor="white"
            )

            st.plotly_chart(fig, width="stretch")

            st.download_button(
                "Download Comparison",
                cross.to_csv().encode("utf-8"),
                file_name="variable_comparison.csv",
                mime="text/csv"
            )

        else:
            st.info("Choose two different variables.")

    else:
        st.info("Not enough categorical variables for comparison.")


# =====================================================
# 13. AUTOMATED INSIGHTS
# =====================================================


elif page == "Automated Insights":
    st.title("💡 Automated Insights")
    st.write("Explore saved findings and analytical reports from Task 3.")
    st.divider()

    # File paths
    insights_path = TASK3_DIR / "Task3_Key_Insights.csv"
    missing_path = TASK3_DIR / "Task3_missing_values_report.csv"
    education_path = TASK3_DIR / "Task3_employment_education.csv"
    remote_path = TASK3_DIR / "Task3_employment_remote.csv"

    # Load CSV safely
    def load_report(path):
        if path.exists():
            try:
                return pd.read_csv(path)
            except Exception as e:
                st.warning(f"Could not read {path.name}: {e}")
        else:
            st.info(f"{path.name} was not found.")
        return None

    # 1. Key insights
    st.subheader("🎯 Key Findings")
    insights_df = load_report(insights_path)

    if insights_df is not None and not insights_df.empty:
        st.dataframe(insights_df, use_container_width=True)
        st.download_button(
            "⬇️ Download Key Insights",
            data=insights_df.to_csv(index=False).encode("utf-8"),
            file_name="Key_Insights_Report.csv",
            mime="text/csv"
        )
    else:
        st.info("No saved key insights are available.")

    st.divider()

    # 2. Data quality report
    st.subheader("🧹 Data Quality Overview")
    missing_df = load_report(missing_path)

    if missing_df is not None and not missing_df.empty:
        st.dataframe(missing_df, use_container_width=True)

        numeric_cols = missing_df.select_dtypes(include="number").columns.tolist()

        if numeric_cols:
            metric_col = numeric_cols[0]
            label_col = missing_df.columns[0]

            quality_chart = missing_df.sort_values(
                metric_col, ascending=False
            ).head(15)

            st.plotly_chart(
                px.bar(
                    quality_chart,
                    x=label_col,
                    y=metric_col,
                    color=metric_col,
                    title=f"Data Quality Report: {metric_col}",
                    template="plotly_white"
                ),
                use_container_width=True
            )

        st.download_button(
            "⬇️ Download Data Quality Report",
            data=missing_df.to_csv(index=False).encode("utf-8"),
            file_name="Data_Quality_Report.csv",
            mime="text/csv"
        )

    st.divider()

    # 3. Employment and education analysis
    st.subheader("🎓 Employment vs Education")
    education_df = load_report(education_path)

    if education_df is not None and not education_df.empty:
        st.dataframe(education_df, use_container_width=True)

        if education_df.shape[1] >= 2:
            chart = px.bar(
                education_df,
                x=education_df.columns[0],
                y=education_df.columns[1],
                color=education_df.columns[0],
                title="Employment and Education Comparison",
                template="plotly_white"
            )
            st.plotly_chart(chart, use_container_width=True)

        st.download_button(
            "⬇️ Download Employment-Education Report",
            data=education_df.to_csv(index=False).encode("utf-8"),
            file_name="Employment_Education_Report.csv",
            mime="text/csv"
        )

    st.divider()

    # 4. Employment and remote work analysis
    st.subheader("🏢 Employment vs Remote Work")
    remote_df = load_report(remote_path)

    if remote_df is not None and not remote_df.empty:
        st.dataframe(remote_df, use_container_width=True)

        if remote_df.shape[1] >= 2:
            chart = px.bar(
                remote_df,
                x=remote_df.columns[0],
                y=remote_df.columns[1],
                color=remote_df.columns[0],
                title="Employment and Remote Work Comparison",
                template="plotly_white"
            )
            st.plotly_chart(chart, use_container_width=True)

        st.download_button(
            "⬇️ Download Employment-Remote Report",
            data=remote_df.to_csv(index=False).encode("utf-8"),
            file_name="Employment_Remote_Report.csv",
            mime="text/csv"
        )

    st.caption(
        "These insights are based on the saved Task 3 analysis outputs. "
        "They describe survey patterns and do not establish causation."
    )


# =====================================================
# 14. REPORT STUDIO
# =====================================================

elif page == "Report Studio":

    st.title("📑 SurveyLens Report Studio")
    st.write("Generate customized analytical reports from the Stack Overflow Developer Survey 2025.")
    st.divider()

    st.subheader("⚙️ Configure Your Report")

    report_name = st.text_input(
        "Report Name",
        value="Stack Overflow Developer Survey Analysis"
    )

    report_sections = st.multiselect(
        "Select report sections",
        [
            "Dataset Overview",
            "Country Distribution",
            "Employment Analysis",
            "Education Analysis",
            "Remote Work Analysis",
            "Technology Analysis",
            "AI Analysis"
        ],
        default=[
            "Dataset Overview",
            "Country Distribution",
            "Employment Analysis",
            "Education Analysis"
        ]
    )

    st.divider()

    st.subheader("📊 Report Preview")

    report_data = []

    # Dataset overview
    if "Dataset Overview" in report_sections:
        report_data.append({
            "Section": "Dataset Overview",
            "Metric": "Total Respondents",
            "Value": len(df)
        })
        report_data.append({
            "Section": "Dataset Overview",
            "Metric": "Total Columns",
            "Value": len(df.columns)
        })
        report_data.append({
            "Section": "Dataset Overview",
            "Metric": "Missing Values",
            "Value": int(df.isnull().sum().sum())
        })

    # Country distribution
    if "Country Distribution" in report_sections and "Country" in df.columns:
        counts = df["Country"].value_counts().head(10)
        for country, count in counts.items():
            report_data.append({
                "Section": "Country Distribution",
                "Metric": str(country),
                "Value": int(count)
            })

    # Employment analysis
    if "Employment Analysis" in report_sections and "Employment" in df.columns:
        counts = df["Employment"].value_counts().head(10)
        for category, count in counts.items():
            report_data.append({
                "Section": "Employment Analysis",
                "Metric": str(category),
                "Value": int(count)
            })

    # Education analysis
    if "Education Analysis" in report_sections and "EdLevel" in df.columns:
        counts = df["EdLevel"].value_counts().head(10)
        for category, count in counts.items():
            report_data.append({
                "Section": "Education Analysis",
                "Metric": str(category),
                "Value": int(count)
            })

    # Remote work analysis
    if "Remote Work Analysis" in report_sections and "RemoteWork" in df.columns:
        counts = df["RemoteWork"].value_counts().head(10)
        for category, count in counts.items():
            report_data.append({
                "Section": "Remote Work Analysis",
                "Metric": str(category),
                "Value": int(count)
            })

    # Technology analysis
    if "Technology Analysis" in report_sections:
        if "LanguageHaveWorkedWith" in df.columns:
            languages = (
                df["LanguageHaveWorkedWith"]
                .dropna()
                .astype(str)
                .str.split(";")
                .explode()
                .str.strip()
                .value_counts()
                .head(10)
            )

            for language, count in languages.items():
                report_data.append({
                    "Section": "Technology Analysis",
                    "Metric": str(language),
                    "Value": int(count)
                })

    # AI analysis
    if "AI Analysis" in report_sections:
        ai_columns = [
            col for col in df.columns
            if "AI" in col.upper()
        ]

        for column in ai_columns[:5]:
            report_data.append({
                "Section": "AI Analysis",
                "Metric": f"Available question: {column}",
                "Value": int(df[column].notna().sum())
            })

    report_df = pd.DataFrame(report_data)

    if not report_df.empty:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Report Sections", len(report_sections))

        with col2:
            st.metric("Report Records", len(report_df))

        with col3:
            st.metric("Dataset Respondents", f"{len(df):,}")

        st.dataframe(
            report_df,
            use_container_width=True
        )

        st.divider()

        st.subheader("📥 Export Your Report")

        csv_data = report_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Complete CSV Report",
            data=csv_data,
            file_name="SurveyLens_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

        # Executive summary
        summary = f"""
SURVEY LENS - EXECUTIVE REPORT
================================

Report Name: {report_name}

Dataset: Stack Overflow Developer Survey 2025

DATASET OVERVIEW
----------------
Total Respondents: {len(df)}
Total Columns: {len(df.columns)}
Missing Values: {int(df.isnull().sum().sum())}

SELECTED SECTIONS
-----------------
{chr(10).join("- " + section for section in report_sections)}

REPORT FINDINGS
---------------
{report_df.to_string(index=False)}

================================
Generated using SurveyLens.
This report describes survey responses and does not establish causation.
"""

        st.download_button(
            "📄 Download Executive Summary",
            data=summary.encode("utf-8"),
            file_name="SurveyLens_Executive_Summary.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:
        st.info("Select at least one section with available data to generate your report.")

    st.caption(
        "SurveyLens Report Studio | Reports are generated from the cleaned survey dataset."
    )

elif page == "Advanced Insights Engine":

    st.title("🧠 Advanced Insights Engine")
    st.write(
        "Discover interesting patterns in the Stack Overflow Developer Survey 2025."
    )

    st.divider()

    # Country insight
    if "Country" in df.columns:
        country_counts = df["Country"].dropna().value_counts()

        if not country_counts.empty:
            st.subheader("🌍 Global Developer Insight")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Most represented country",
                    country_counts.index[0]
                )

            with col2:
                st.metric(
                    "Respondents",
                    f"{country_counts.iloc[0]:,}"
                )

    # Employment insight
    if "Employment" in df.columns:
        employment_counts = df["Employment"].dropna().value_counts()

        if not employment_counts.empty:
            st.subheader("💼 Employment Insight")

            st.metric(
                "Most common employment response",
                employment_counts.index[0]
            )

            st.plotly_chart(
                px.bar(
                    employment_counts.head(10).reset_index(),
                    x="Employment",
                    y="count",
                    template="plotly_white",
                    title="Employment Response Distribution"
                ),
                use_container_width=True
            )

    # Programming language insight
    if "LanguageHaveWorkedWith" in df.columns:
        languages = (
            df["LanguageHaveWorkedWith"]
            .dropna()
            .astype(str)
            .str.split(";")
            .explode()
            .str.strip()
        )

        language_counts = languages.value_counts()

        if not language_counts.empty:
            st.subheader("💻 Technology Insight")

            st.metric(
                "Most reported programming language",
                language_counts.index[0]
            )

            language_chart = (
                language_counts.head(10)
                .rename_axis("Language")
                .reset_index(name="Respondents")
            )

            st.plotly_chart(
                px.bar(
                    language_chart,
                    x="Respondents",
                    y="Language",
                    orientation="h",
                    template="plotly_white",
                    title="Top 10 Programming Languages"
                ),
                use_container_width=True
            )

    st.caption(
        "Insights are descriptive findings from the available survey sample."
    )

elif page == "Country Comparison Studio":

    st.title("🌍 Country Comparison Studio")

    st.write(
        "Compare developer demographics, employment "
        "and remote-work patterns across countries."
    )

    st.divider()

    if "Country" not in df.columns:
        st.warning("Country column is not available.")

    else:
        country_data = df.dropna(subset=["Country"]).copy()

        countries = sorted(
            country_data["Country"].unique().tolist()
        )

        selected_countries = st.multiselect(
            "Select 2–5 countries to compare",
            countries,
            default=countries[:2]
        )

        if len(selected_countries) < 2:
            st.info("Please select at least two countries.")

        elif len(selected_countries) > 5:
            st.warning("Please select a maximum of five countries.")

        else:
            comparison = country_data[
                country_data["Country"].isin(selected_countries)
            ]

            # Respondent comparison
            st.subheader("📊 Respondent Comparison")

            country_counts = (
                comparison["Country"]
                .value_counts()
                .reindex(selected_countries, fill_value=0)
                .rename_axis("Country")
                .reset_index(name="Respondents")
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Countries selected",
                    len(selected_countries)
                )

            with col2:
                st.metric(
                    "Total respondents",
                    f"{len(comparison):,}"
                )

            st.plotly_chart(
                px.bar(
                    country_counts,
                    x="Country",
                    y="Respondents",
                    color="Country",
                    template="plotly_white",
                    title="Respondents by Country"
                ),
                use_container_width=True
            )

            # Employment comparison
            if "Employment" in comparison.columns:

                st.subheader("💼 Employment Comparison")

                employment_data = (
                    comparison.groupby(
                        ["Country", "Employment"]
                    )
                    .size()
                    .reset_index(name="Respondents")
                )

                st.plotly_chart(
                    px.bar(
                        employment_data,
                        x="Country",
                        y="Respondents",
                        color="Employment",
                        barmode="group",
                        template="plotly_white",
                        title="Employment Categories Across Countries"
                    ),
                    use_container_width=True
                )

            # Remote work comparison
            if "RemoteWork" in comparison.columns:

                st.subheader("🏠 Remote Work Comparison")

                remote_data = (
                    comparison.groupby(
                        ["Country", "RemoteWork"]
                    )
                    .size()
                    .reset_index(name="Respondents")
                )

                st.plotly_chart(
                    px.bar(
                        remote_data,
                        x="Country",
                        y="Respondents",
                        color="RemoteWork",
                        barmode="stack",
                        template="plotly_white",
                        title="Remote Work Patterns Across Countries"
                    ),
                    use_container_width=True
                )

            # Education comparison
            if "EdLevel" in comparison.columns:

                st.subheader("🎓 Education Comparison")

                education_data = (
                    comparison.groupby(
                        ["Country", "EdLevel"]
                    )
                    .size()
                    .reset_index(name="Respondents")
                )

                st.plotly_chart(
                    px.bar(
                        education_data,
                        x="Country",
                        y="Respondents",
                        color="EdLevel",
                        barmode="group",
                        template="plotly_white",
                        title="Education Levels Across Countries"
                    ),
                    use_container_width=True
                )

            st.download_button(
                "⬇️ Download Comparison Data",
                data=comparison.to_csv(index=False).encode("utf-8"),
                file_name="country_comparison.csv",
                mime="text/csv"
            )


elif page == "AI Adoption Analytics":

    st.title("🤖 AI Adoption Analytics")
    st.caption("Understand how developers use and perceive AI tools.")
    st.divider()

    # Identify AI-related columns
    ai_columns = [
        col for col in df.columns
        if "AI" in col.upper()
    ]

    if not ai_columns:
        st.warning("No AI-related columns found in the dataset.")

    else:
        selected_ai = st.selectbox(
            "Select AI survey question",
            ai_columns
        )

        ai_data = df[selected_ai].dropna().astype(str)

        if ai_data.empty:
            st.info("No responses available for this question.")

        else:
            # Response analysis
            ai_counts = (
                ai_data.value_counts()
                .head(15)
                .rename_axis("Response")
                .reset_index(name="Respondents")
            )

            total_responses = len(ai_data)
            unique_responses = ai_data.nunique()
            top_response = ai_counts.iloc[0]["Response"]

            # KPI metrics
            c1, c2, c3 = st.columns(3)

            c1.metric("Total Responses", f"{total_responses:,}")
            c2.metric("Unique Responses", unique_responses)
            c3.metric("Most Common Response", str(top_response)[:25])

            st.divider()

            # Response distribution
            st.subheader("📊 AI Response Distribution")

            fig = px.bar(
                ai_counts,
                x="Respondents",
                y="Response",
                orientation="h",
                color="Respondents",
                color_continuous_scale="Viridis",
                template="plotly_white",
                title="Most Common AI Responses"
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"},
                height=500
            )

            st.plotly_chart(fig, use_container_width=True)

            # Employment comparison
            if "Employment" in df.columns:

                st.subheader("💼 AI Responses by Employment")

                comparison = pd.crosstab(
                    df.loc[ai_data.index, "Employment"],
                    df.loc[ai_data.index, selected_ai]
                )

                st.dataframe(
                    comparison,
                    use_container_width=True
                )

            # Download report
            st.divider()
            st.subheader("📥 Export AI Adoption Report")

            st.download_button(
                label="Download AI Analytics CSV",
                data=ai_counts.to_csv(index=False).encode("utf-8"),
                file_name="AI_Adoption_Analytics.csv",
                mime="text/csv"
            )


elif page == "Correlation Explorer":

    st.title("📊 Correlation Explorer")

    st.write(
        "Explore relationships between numerical variables "
        "from the Stack Overflow Developer Survey."
    )

    st.divider()

    # Load Week 3 correlation CSV
    correlation_path = (
        TASK3_DIR / "Task3_correlation_matrix.csv"
    )

    if correlation_path.exists():

        corr_df = pd.read_csv(correlation_path, index_col=0)

        # Convert values to numeric
        corr_df = corr_df.apply(
            pd.to_numeric, errors="coerce"
        )

        corr_df = corr_df.dropna(
            axis=0, how="all"
        ).dropna(axis=1, how="all")

        if corr_df.empty:
            st.warning("No numerical correlation data found.")

        else:
            st.subheader("Correlation Heatmap")

            st.plotly_chart(
                px.imshow(
                    corr_df,
                    text_auto=".2f",
                    color_continuous_scale="RdBu_r",
                    zmin=-1,
                    zmax=1,
                    aspect="auto",
                    title="Variable Correlation Matrix"
                ),
                use_container_width=True
            )

            # Extract unique correlation pairs
            pairs = []

            for i in range(len(corr_df.columns)):
                for j in range(i + 1, len(corr_df.columns)):

                    value = corr_df.iloc[i, j]

                    if pd.notna(value):
                        pairs.append({
                            "Variable 1": corr_df.columns[i],
                            "Variable 2": corr_df.columns[j],
                            "Correlation": value
                        })

            pairs_df = pd.DataFrame(pairs)

            if not pairs_df.empty:

                pairs_df["Absolute Correlation"] = (
                    pairs_df["Correlation"].abs()
                )

                pairs_df = pairs_df.sort_values(
                    "Absolute Correlation",
                    ascending=False
                )

                st.subheader("Strongest Relationships")

                threshold = st.slider(
                    "Minimum absolute correlation",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.3,
                    step=0.05
                )

                filtered_pairs = pairs_df[
                    pairs_df["Absolute Correlation"] >= threshold
                ]

                st.dataframe(
                    filtered_pairs.drop(
                        columns=["Absolute Correlation"]
                    ),
                    use_container_width=True
                )

                positive = pairs_df[
                    pairs_df["Correlation"] > 0
                ].head(5)

                negative = (
                    pairs_df[
                        pairs_df["Correlation"] < 0
                    ]
                    .sort_values("Correlation")
                    .head(5)
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("### 🟢 Positive Relationships")
                    st.dataframe(
                        positive.drop(
                            columns=["Absolute Correlation"]
                        ),
                        use_container_width=True
                    )

                with col2:
                    st.markdown("### 🔴 Negative Relationships")
                    st.dataframe(
                        negative.drop(
                            columns=["Absolute Correlation"]
                        ),
                        use_container_width=True
                    )

                st.download_button(
                    "⬇️ Download Correlation Results",
                    data=pairs_df.to_csv(
                        index=False
                    ).encode("utf-8"),
                    file_name="correlation_results.csv",
                    mime="text/csv"
                )

    else:
        st.error(
            "Task3_correlation_matrix.csv was not found. "
            "Please check your Task 3 folder."
        )


elif page == "Data Laboratory":

    st.title("🧪 SurveyLens Data Laboratory")
    st.write("Explore, filter, profile and analyze the cleaned Stack Overflow Developer Survey dataset.")
    st.divider()

    # ------------------------------------------
    # 1. DATASET OVERVIEW
    # ------------------------------------------

    st.subheader("📊 Dataset Overview")

    total_rows = len(df)
    total_columns = len(df.columns)
    total_missing = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Records", f"{total_rows:,}")
    c2.metric("Total Columns", f"{total_columns:,}")
    c3.metric("Missing Values", f"{total_missing:,}")
    c4.metric("Duplicate Rows", f"{duplicate_rows:,}")

    st.divider()

    # ------------------------------------------
    # 2. INTERACTIVE DATA FILTERING
    # ------------------------------------------

    st.subheader("🔍 Interactive Data Explorer")

    filtered_df = df.copy()

    with st.expander("⚙️ Configure Dataset Filters", expanded=True):

        available_filter_columns = [
            col for col in [
                "Country",
                "Employment",
                "EdLevel",
                "RemoteWork",
                "Age"
            ]
            if col in df.columns
        ]

        selected_filters = st.multiselect(
            "Choose columns to filter",
            available_filter_columns
        )

        for column in selected_filters:

            unique_values = (
                df[column]
                .dropna()
                .astype(str)
                .value_counts()
                .head(100)
                .index.tolist()
            )

            selected_values = st.multiselect(
                f"Select {column}",
                unique_values,
                key=f"lab_filter_{column}"
            )

            if selected_values:
                filtered_df = filtered_df[
                    filtered_df[column].astype(str).isin(selected_values)
                ]

    st.success(
        f"Showing {len(filtered_df):,} records out of {len(df):,} total records."
    )

    st.dataframe(
        filtered_df.head(500),
        use_container_width=True,
        height=350
    )

    st.caption("Preview is limited to 500 rows for smoother performance.")

    st.download_button(
        "⬇️ Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="SurveyLens_Filtered_Dataset.csv",
        mime="text/csv"
    )

    st.divider()

    # ------------------------------------------
    # 3. COLUMN PROFILING
    # ------------------------------------------

    st.subheader("📋 Column Profiling")

    selected_column = st.selectbox(
        "Choose a column to inspect",
        df.columns.tolist()
    )

    column_data = df[selected_column]

    profile = pd.DataFrame({
        "Property": [
            "Column Name",
            "Data Type",
            "Total Records",
            "Non-Missing Values",
            "Missing Values",
            "Missing Percentage",
            "Unique Values"
        ],
        "Value": [
            selected_column,
            str(column_data.dtype),
            len(column_data),
            int(column_data.notna().sum()),
            int(column_data.isna().sum()),
            f"{column_data.isna().mean() * 100:.2f}%",
            int(column_data.nunique())
        ]
    })

    st.dataframe(profile, use_container_width=True)

    st.write("**Sample Values**")
    st.write(column_data.dropna().astype(str).head(10).tolist())

    st.divider()

    # ------------------------------------------
    # 4. MISSING VALUE ANALYSIS
    # ------------------------------------------

    st.subheader("🧹 Missing Value Analysis")

    missing_report = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    missing_report = missing_report.sort_values(
        "Missing Percentage",
        ascending=False
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Columns With Missing Data",
            int((missing_report["Missing Values"] > 0).sum())
        )

    with col2:
        st.metric(
            "Complete Columns",
            int((missing_report["Missing Values"] == 0).sum())
        )

    st.dataframe(
        missing_report,
        use_container_width=True
    )

    missing_chart_data = missing_report[
        missing_report["Missing Values"] > 0
    ].head(15)

    if not missing_chart_data.empty:
        st.plotly_chart(
            px.bar(
                missing_chart_data,
                x="Missing Percentage",
                y="Column",
                orientation="h",
                color="Missing Percentage",
                title="Top 15 Columns by Missing Data",
                template="plotly_white",
                color_continuous_scale="Purples"
            ),
            use_container_width=True
        )

    st.download_button(
        "⬇️ Download Missing Value Report",
        data=missing_report.to_csv(index=False).encode("utf-8"),
        file_name="SurveyLens_Missing_Values.csv",
        mime="text/csv"
    )

    st.divider()

    # ------------------------------------------
    # 5. DUPLICATE ANALYSIS
    # ------------------------------------------

    st.subheader("🔁 Duplicate Record Analysis")

    duplicate_count = int(df.duplicated().sum())
    unique_count = len(df) - duplicate_count

    d1, d2 = st.columns(2)

    d1.metric("Unique Records", f"{unique_count:,}")
    d2.metric("Duplicate Records", f"{duplicate_count:,}")

    if duplicate_count > 0:
        st.warning(
            "Duplicate rows were detected. Review them before deciding whether to remove them."
        )

        duplicate_df = df[df.duplicated(keep=False)]

        st.dataframe(
            duplicate_df.head(100),
            use_container_width=True
        )
    else:
        st.success("No duplicate rows were detected.")

    st.divider()

    # ------------------------------------------
    # 6. NUMERICAL ANALYSIS
    # ------------------------------------------

    st.subheader("📈 Numerical Data Explorer")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:

        numeric_column = st.selectbox(
            "Select numerical column",
            numeric_columns,
            key="lab_numeric_column"
        )

        numeric_data = df[numeric_column].dropna()

        if not numeric_data.empty:

            n1, n2, n3 = st.columns(3)

            n1.metric(
                "Mean",
                f"{numeric_data.mean():,.2f}"
            )

            n2.metric(
                "Median",
                f"{numeric_data.median():,.2f}"
            )

            n3.metric(
                "Standard Deviation",
                f"{numeric_data.std():,.2f}"
            )

            st.plotly_chart(
                px.histogram(
                    numeric_data,
                    x=numeric_column,
                    nbins=30,
                    title=f"Distribution of {numeric_column}",
                    template="plotly_white"
                ),
                use_container_width=True
            )

            st.write("**Statistical Summary**")
            st.dataframe(
                numeric_data.describe().to_frame(
                    name="Statistics"
                ),
                use_container_width=True
            )

    else:
        st.info("No numerical columns are available.")

    st.divider()

    # ------------------------------------------
    # 7. CATEGORICAL ANALYSIS
    # ------------------------------------------

    st.subheader("📊 Categorical Data Explorer")

    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    if categorical_columns:

        categorical_column = st.selectbox(
            "Select categorical column",
            categorical_columns,
            key="lab_categorical_column"
        )

        category_counts = (
            df[categorical_column]
            .dropna()
            .astype(str)
            .value_counts()
            .head(15)
            .rename_axis("Category")
            .reset_index(name="Respondents")
        )

        if not category_counts.empty:

            st.plotly_chart(
                px.bar(
                    category_counts,
                    x="Respondents",
                    y="Category",
                    orientation="h",
                    color="Respondents",
                    title=f"Top Categories: {categorical_column}",
                    template="plotly_white"
                ),
                use_container_width=True
            )

            st.dataframe(
                category_counts,
                use_container_width=True
            )

            st.download_button(
                "⬇️ Download Category Analysis",
                data=category_counts.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="SurveyLens_Category_Analysis.csv",
                mime="text/csv"
            )

    else:
        st.info("No categorical columns are available.")

    st.divider()

    st.caption(
        "SurveyLens Data Laboratory | Interactive data exploration "
        "based on the cleaned Stack Overflow Developer Survey 2025."
    )


# =====================================================
# 16. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center;color:#9AABC7;padding:15px;">
    <b>SurveyLens</b> | Developer Intelligence Platform<br>
    Stack Overflow Developer Survey 2025
</div>
""", unsafe_allow_html=True)
