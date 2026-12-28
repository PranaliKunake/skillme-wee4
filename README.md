# 📊 SurveyLens – Developer Intelligence Platform

**SurveyLens** is an interactive data analytics and visualization platform built using the Stack Overflow Developer Survey 2025 dataset.

The platform transforms developer survey data into meaningful insights through interactive dashboards, visualizations, comparisons, and analytical reports.

It was developed as part of my **SkillMe Online Internship**, covering data cleaning, exploratory data analysis, advanced analytics, and dashboard development.

## 🚀 Project Overview

SurveyLens helps explore the global developer community by analyzing:

- Developer demographics and education.
- Employment and remote work trends.
- Programming languages and technology preferences.
- AI-related survey responses and adoption trends.
- Developer behaviour and experience.
- Relationships between numerical variables.

The main goal is to convert raw survey data into an interactive and easy-to-understand analytical platform.

## ✨ Key Features

### 1. Executive Overview
- Overall dataset statistics.
- Key performance indicators.
- Developer survey summaries.
- Important analytical insights.

### 2. Global Explorer
- Global developer distribution.
- Interactive country-level exploration.
- Country-wise respondent analysis.

### 3. Country Comparison Studio
- Compare multiple countries.
- Explore employment, education, and remote work trends.

### 4. People Analytics
- Age distribution.
- Education analysis.
- Employment patterns.
- Remote work insights.

### 5. Technology Intelligence
- Programming language analysis.
- Popular technology trends.
- Language diversity exploration.

### 6. AI Intelligence
- Explore AI-related survey questions.
- Analyze developer responses.
- Visualize AI-related trends.

### 7. AI Adoption Analytics
- AI response distribution.
- Employment-wise response comparison.
- Downloadable analytics reports.

### 8. Developer Behaviour
- Explore developer experience and behaviour patterns.

### 9. Correlation Explorer
- Interactive correlation heatmap.
- Identify positive and negative relationships.
- Filter correlation pairs by strength.

### 10. Automated Insights
- Analyze previously generated reports.
- Explore important findings from the survey.

### 11. Advanced Insights Engine
- Generate additional insights from available survey data.

### 12. Report Studio
- Generate customized analytical reports.
- Preview and download reports.

### 13. Data Laboratory
- Explore dataset columns.
- Analyze missing values and duplicates.
- Perform interactive data exploration.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and application development |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| Jupyter Notebook | Data analysis and exploration |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
SurveyLens/
│
├── Task 1/
│
├── Task 2/
│   └── stackoverflow_cleaned.csv
│
├── Task 3/
│   ├── Task3_correlation_matrix.csv
│   ├── Task3_employment_education.csv
│   ├── Task3_employment_remote.csv
│   ├── Task3_Key_Insights.csv
│   ├── Task3_missing_values_report.csv
│   ├── Task3_Graphs/
│   ├── Univariate/
│   └── Advanced/
│
└── Task 4/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    └── screenshots/
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/PranaliKunake/SurveyLens.git
```

### Step 2: Navigate to the project folder

```bash
cd SurveyLens
```

### Step 3: Install dependencies

```bash
pip install -r "Task 4/requirements.txt"
```

### Step 4: Check the dataset files

Make sure the required cleaned dataset from Task 2 and analytical CSV files from Task 3 are available in their respective folders.

Preserve the project folder structure so the dashboard can locate the files.

### Step 5: Run the Streamlit application

```bash
cd "Task 4"
streamlit run app.py
```

The application will open in your browser.

## 📈 Data Source

**Dataset:** Stack Overflow Developer Survey 2025

The dataset contains developer responses related to demographics, education, employment, programming technologies, AI, and working preferences.

Dataset source:

https://survey.stackoverflow.co/

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Data visualization.
- Feature engineering.
- Working with real-world survey data.
- Building interactive dashboards.
- Extracting meaningful insights.
- Developing data-driven applications using Streamlit.

## 🔮 Future Improvements

- Integrate additional developer survey datasets.
- Improve analytical insights.
- Add more interactive comparisons.
- Explore advanced AI-powered analytical capabilities.

## 👩‍💻 Author

**Pranali Kunake**

- GitHub: https://github.com/PranaliKunake
- LinkedIn: https://www.linkedin.com/in/pranali-kunake-b2a876384/

---

⭐ If you find this project interesting, feel free to explore the repository!

**SurveyLens – Turning Developer Survey Data into Meaningful Insights.**
