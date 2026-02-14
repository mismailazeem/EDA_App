# Product Requirements Document (PRD)
## Universal EDA (Exploratory Data Analysis) Application — v2.0

---

## 1. Product Overview

A **Streamlit-based web application** that enables users to perform comprehensive Exploratory Data Analysis on **any structured dataset** — with or without time-series columns. Users can upload CSV/Excel/TSV/JSON/Parquet files, get automated insights, generate interactive visualizations via Plotly, and **download any chart as PNG, SVG, or JPEG**.

**v2.0** adds an **auto-generated dashboard**, **statistical hypothesis testing**, **data transformation & cleaning**, and an **AI-powered insights engine**.

---

## 2. Problem Statement

Data analysts and business users frequently need to explore unfamiliar datasets — understanding distributions, spotting correlations, detecting outliers, and identifying time-based trends. Building custom scripts for each dataset is repetitive and time-consuming.

**This application eliminates that friction** by providing a single, reusable tool that auto-detects column types and generates relevant EDA outputs for any dataset.

---

## 3. Target Users

| User Persona | Description |
|---|---|
| **Data Analysts** | Need quick dataset profiling before deep analysis |
| **Business Users** | Want visual summaries without writing code |
| **Students / Learners** | Learning EDA concepts with interactive feedback |
| **Data Engineers** | Quick data quality checks on incoming datasets |
| **Data Scientists** | Need statistical tests and data transformations pre-modeling |

---

## 4. Tech Stack

| Layer | Technology |
|---|---|
| **Frontend / UI** | Streamlit |
| **Language** | Python 3.10+ |
| **Visualization** | Plotly, Plotly Express |
| **Data Processing** | Pandas, NumPy |
| **Statistical Analysis** | SciPy, Statsmodels |
| **ML / Clustering** | Scikit-learn |
| **Time-Series Detection** | Pandas datetime inference |
| **Export** | Kaleido (PNG/SVG/JPEG export) |
| **Environment** | `.venv` virtual environment in workspace |

---

## 5. Functional Requirements

### 5.1 Data Upload & Preview (existing)
- **FR-01**: Upload CSV, Excel, TSV, JSON, Parquet files
- **FR-02**: Display first/last N rows with configurable row count
- **FR-03**: Show dataset shape (rows × columns)
- **FR-04**: Auto-detect column types: Numeric, Categorical, Datetime

### 5.2 Data Summary & Statistics (existing)
- **FR-05**: Descriptive statistics for numeric columns
- **FR-06**: Value counts and frequency distribution for categorical columns
- **FR-07**: Missing values summary with visual heatmap
- **FR-08**: Duplicate row detection and count
- **FR-09**: Unique value counts per column

### 5.3 Univariate Analysis (existing)
- **FR-10** to **FR-14**: Histograms, box plots, bar charts, violin plots, density plots

### 5.4 Bivariate / Multivariate Analysis (existing)
- **FR-15** to **FR-19**: Scatter, correlation heatmap, pair plots, grouped bars, bubble charts

### 5.5 Time-Series Analysis (existing)
- **FR-20** to **FR-25**: Auto-detect, trend lines, rolling averages, decomposition, resampling

### 5.6 Outlier Detection (existing)
- **FR-26** to **FR-29**: IQR, Z-score methods, visual highlighting, downloadable table

### 5.7 Data Filtering & Export (existing)
- **FR-30** to **FR-36**: Dynamic filters, PNG/SVG/JPEG download, ZIP bulk export

---

### 5.8 🆕 Auto-Generated Dashboard
- **FR-37**: On data load, auto-generate a **single-page dashboard** with the most important KPIs and charts
- **FR-38**: Dashboard layout includes:
  - **KPI row**: Total rows, columns, missing %, duplicate %, memory usage
  - **Distribution overview**: Auto-select top 3 numeric columns → mini histograms
  - **Categorical breakdown**: Auto-select top 2 categorical columns → donut charts
  - **Correlation snapshot**: Top 5 strongest correlations displayed as a ranked list
  - **Time-series sparkline**: If datetime detected, a mini trend for the first numeric column
  - **Data quality score**: Calculated as `(1 - missing%) × (1 - duplicate%)` shown as a gauge
- **FR-39**: Dashboard is **fully interactive** — clicking any mini chart expands to full view
- **FR-40**: Dashboard refreshes reactively when sidebar filters change

### 5.9 🆕 Statistical Hypothesis Testing
- **FR-41**: **Normality tests** — Shapiro-Wilk and D'Agostino K² for any numeric column
- **FR-42**: **T-test** — Independent two-sample t-test comparing a numeric column across two groups of a categorical column
- **FR-43**: **ANOVA** — One-way ANOVA for a numeric column across 3+ groups
- **FR-44**: **Chi-Square test** — Test of independence between two categorical columns
- **FR-45**: **Correlation significance** — P-values for Pearson/Spearman correlations
- **FR-46**: Results displayed with p-values, test statistics, effect sizes, and plain-English interpretation

### 5.10 🆕 Data Transformation & Cleaning
- **FR-47**: **Handle missing values** — Drop rows, drop columns, fill with mean/median/mode/custom value
- **FR-48**: **Remove duplicates** — One-click duplicate removal with preview
- **FR-49**: **Column type casting** — Convert columns between numeric, categorical, datetime
- **FR-50**: **Log / Square-root / Box-Cox transforms** — Apply and preview on numeric columns
- **FR-51**: **Standardization / Normalization** — Z-score standardization, Min-Max scaling
- **FR-52**: **Encoding** — Label encoding and one-hot encoding for categorical columns
- **FR-53**: **Download transformed dataset** — Export cleaned/transformed data as CSV

### 5.11 🆕 AI-Powered Insights Engine
- **FR-54**: Auto-generate **text narratives** summarizing key findings per column
- **FR-55**: **Skewness & kurtosis alerts** — flag heavily skewed or leptokurtic columns
- **FR-56**: **Anomaly summary** — auto-identify columns with unusual distributions
- **FR-57**: **Correlation insights** — highlight unexpected strong/weak correlations
- **FR-58**: **Recommendations** — suggest next analysis steps based on data characteristics (e.g., "This column has high cardinality — consider grouping")
- **FR-59**: All insights are rule-based (no external API required)

---

## 6. Non-Functional Requirements

| ID | Requirement | Target |
|---|---|---|
| **NFR-01** | Page load time for 100K-row dataset | < 5 seconds |
| **NFR-02** | Chart render time | < 2 seconds per chart |
| **NFR-03** | Max file upload size | 200 MB (configurable) |
| **NFR-04** | Browser compatibility | Chrome, Firefox, Edge (latest) |
| **NFR-05** | Responsive layout | Usable on 1024px+ screens |
| **NFR-06** | Error handling | Graceful messages for bad data types, missing cols |

---

## 7. Application Architecture

```
EDA_HealthCare_Project/
│
├── .venv/                     # Python virtual environment
├── app.py                     # Main Streamlit entry point
├── requirements.txt           # Python dependencies
├── prd.md                     # This document
│
├── utils/
│   ├── __init__.py
│   ├── data_loader.py         # File upload, parsing, type detection
│   ├── data_summary.py        # Descriptive stats, missing values, duplicates
│   ├── univariate.py          # Histograms, box plots, bar charts, violin
│   ├── bivariate.py           # Scatter, correlation, pair plots, grouped bars
│   ├── time_series.py         # Time-series detection, trends, decomposition
│   ├── outlier_detection.py   # IQR, Z-score outlier methods
│   ├── export.py              # PNG/SVG/JPEG download helpers, ZIP bundling
│   ├── dashboard.py           # 🆕 Auto-generated dashboard builder
│   ├── statistics.py          # 🆕 Hypothesis testing (t-test, ANOVA, chi-sq)
│   ├── transformations.py     # 🆕 Data cleaning & transformations
│   └── insights.py            # 🆕 Rule-based AI insights engine
│
└── assets/
    └── style.css              # Custom Streamlit CSS overrides
```

---

## 8. UI Layout (v2.0)

```
┌─────────────────────────────────────────────────────────────┐
│  🔬 Universal EDA Explorer v2                 [Dark Theme]  │
├──────────┬──────────────────────────────────────────────────┤
│ SIDEBAR  │  Tab 1: 🎯 Dashboard  (NEW — auto-generated)    │
│          │    - KPI cards, mini charts, quality gauge        │
│ Upload   │                                                  │
│ File     │  Tab 2: 📊 Overview & Summary                   │
│          │                                                  │
│ Filters  │  Tab 3: 📈 Univariate Analysis                  │
│          │                                                  │
│ Settings │  Tab 4: 🔗 Bivariate / Multivariate             │
│          │                                                  │
│          │  Tab 5: ⏱️ Time-Series (if detected)            │
│          │                                                  │
│          │  Tab 6: 🔍 Outlier Detection                     │
│          │                                                  │
│          │  Tab 7: 📐 Statistical Tests  (NEW)             │
│          │    - Normality, t-test, ANOVA, chi-square        │
│          │                                                  │
│          │  Tab 8: 🔧 Transform & Clean  (NEW)             │
│          │    - Missing values, encoding, scaling, export    │
│          │                                                  │
│          │  Tab 9: 💡 AI Insights  (NEW)                   │
│          │    - Auto narratives, recommendations             │
│          │                                                  │
│          │  Tab 10: 📥 Export                               │
└──────────┴──────────────────────────────────────────────────┘
```

---

## 9. Dependencies (`requirements.txt`)

```
streamlit>=1.30.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.18.0
scipy>=1.11.0
statsmodels>=0.14.0
openpyxl>=3.1.0
kaleido>=0.2.1
xlrd>=2.0.0
scikit-learn>=1.3.0
```

---

## 10. Success Metrics

| Metric | Target |
|---|---|
| Dataset upload to first chart | < 10 seconds |
| All chart types render without errors | 100% for valid datasets .csv, .xlsx or any other data files |
| PNG, SVG and JPEG download works for every chart | 100% |
| Time-series auto-detection accuracy | > 95% of datetime columns |
| Dashboard auto-generates for any valid dataset | 100% |
| Statistical tests return correct p-values | Validated against SciPy |
| Zero crashes on datasets up to 500K rows | ✅ |

---

> **Document Version**: 2.0
> **Created**: February 13, 2026
> **Updated**: February 13, 2026
> **Status**: Approved — In Development
