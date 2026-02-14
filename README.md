# 🔬 Universal EDA Explorer v2.0

A powerful, interactive **Exploratory Data Analysis** web application built with **Streamlit** and **Plotly**. Upload any structured dataset and get instant dashboards, statistical tests, data transformations, AI-powered insights, and export-ready visualizations — all without writing a single line of code.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-3F4F75?logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

### 🎯 Auto-Generated Dashboard
- **KPI Cards** — rows, columns, missing %, duplicates %, memory usage
- **Data Quality Gauge** — combined missing + duplicate score
- **Distribution Overview** — auto-selected mini histograms for top numeric columns
- **Categorical Breakdown** — donut charts for top categorical columns
- **Correlation Snapshot** — top 5 strongest correlations ranked
- **Time-Series Sparkline** — auto-detected trend preview

### 📊 Comprehensive EDA
- **Overview** — data preview, descriptive stats, missing value heatmap, dtype distribution
- **Univariate** — histograms, box plots, violin plots, KDE density plots, bar charts
- **Bivariate** — scatter plots (with trendlines), correlation heatmaps, grouped bar charts, bubble charts, pair plots
- **Time-Series** — trend lines, rolling averages, seasonal decomposition, resampling
- **Outlier Detection** — IQR and Z-score methods with visual highlighting

### 📐 Statistical Hypothesis Testing
- **Normality Tests** — Shapiro-Wilk, D'Agostino K² with Q-Q plots
- **T-Test** — independent two-sample with Cohen's d effect size
- **ANOVA** — one-way with eta squared (η²)
- **Chi-Square** — test of independence with Cramér's V
- **Correlation Significance** — Pearson, Spearman, Kendall with p-values

### 🔧 Data Transformation & Cleaning
- **Missing Values** — 9 strategies (mean, median, mode, forward/backward fill, drop, custom)
- **Duplicate Removal** — one-click with keep options
- **Type Casting** — convert between numeric, categorical, datetime, boolean
- **Math Transforms** — log, log10, sqrt, square, reciprocal, Box-Cox
- **Feature Scaling** — Z-score standardization, Min-Max normalization
- **Encoding** — label encoding, one-hot encoding
- **Export** — download transformed dataset as CSV

### 💡 AI-Powered Insights (Rule-Based)
- Auto-generated **text narratives** for every column (skewness, kurtosis, distribution shape)
- **Correlation insights** — flags strong/weak/unexpected correlations
- **Anomaly detection** — identifies unusual distributions, extreme outliers, high cardinality
- **Actionable recommendations** — suggests next analysis steps based on your data
- No external API needed — fully offline and deterministic

### 📥 Export
- Download any individual chart as **PNG**, **SVG**, or **JPEG**
- **Bulk ZIP export** of all charts generated during the session

---

## 📁 Supported File Formats

| Format | Extensions |
|--------|-----------|
| CSV | `.csv` |
| Excel | `.xlsx`, `.xls` |
| TSV | `.tsv` |
| JSON | `.json` |
| Parquet | `.parquet` |

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.10+** installed on your system

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/universal-eda-explorer.git
   cd universal-eda-explorer
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**

   - **Windows:**
     ```bash
     .venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open in browser** — the app will open automatically at `http://localhost:8501`

---

## 🎮 How to Use

### Step 1: Upload Your Data
- Click **"Choose a file"** in the sidebar
- Upload any CSV, Excel, TSV, JSON, or Parquet file (up to 200 MB)
- The app auto-detects column types (numeric, categorical, datetime)

### Step 2: Explore the Dashboard
- The **🎯 Dashboard** tab auto-generates a summary with KPIs, charts, and quality metrics
- Use sidebar **filters** to slice and dice data dynamically

### Step 3: Deep-Dive Analysis
Navigate through the tabs:

| Tab | What It Does |
|-----|-------------|
| 📊 **Overview** | Data preview, descriptive stats, missing values |
| 📈 **Univariate** | Single-column distributions and plots |
| 🔗 **Bivariate** | Relationships between columns |
| ⏱️ **Time-Series** | Trends, rolling averages, decomposition |
| 🔍 **Outliers** | Detect and visualize outliers |
| 📐 **Statistical Tests** | Run hypothesis tests with p-values |
| 🔧 **Transform & Clean** | Handle missing data, encode, scale |
| 💡 **AI Insights** | Auto-generated narratives and recommendations |
| 📥 **Export** | Download charts as PNG/SVG/JPEG or ZIP |

### Step 4: Export Results
- Click the **download button** below any chart for individual export
- Go to the **📥 Export** tab to bulk-download all charts as a ZIP file
- Use **🔧 Transform & Clean** → download transformed dataset as CSV

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Frontend / UI | [Streamlit](https://streamlit.io/) |
| Visualizations | [Plotly](https://plotly.com/python/) |
| Data Processing | [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/) |
| Statistical Analysis | [SciPy](https://scipy.org/), [Statsmodels](https://www.statsmodels.org/) |
| ML / Scaling | [Scikit-learn](https://scikit-learn.org/) |
| Chart Export | [Kaleido](https://github.com/plotly/Kaleido) |
| Excel Support | [Openpyxl](https://openpyxl.readthedocs.io/), [Xlrd](https://xlrd.readthedocs.io/) |

---

## 📂 Project Structure

```
universal-eda-explorer/
│
├── app.py                      # Main Streamlit application (10 tabs)
├── requirements.txt            # Python dependencies
├── prd.md                      # Product Requirements Document
├── README.md                   # This file
│
├── utils/
│   ├── __init__.py
│   ├── data_loader.py          # File upload, parsing, type detection, filters
│   ├── data_summary.py         # Descriptive stats, missing values, duplicates
│   ├── univariate.py           # Histograms, box plots, violin, bar, KDE
│   ├── bivariate.py            # Scatter, correlation, pair plots, bubble
│   ├── time_series.py          # Trends, rolling avg, decomposition
│   ├── outlier_detection.py    # IQR, Z-score methods
│   ├── export.py               # PNG/SVG/JPEG download, ZIP bundling
│   ├── dashboard.py            # Auto-generated dashboard builder
│   ├── statistics.py           # Hypothesis testing (t-test, ANOVA, chi-sq)
│   ├── transformations.py      # Data cleaning & transformations
│   └── insights.py             # Rule-based AI insights engine
│
└── assets/
    └── style.css               # Custom dark theme CSS
```

---

## 📋 Dependencies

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

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. **Fork** the repository
2. Create a **feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. Open a **Pull Request**

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 🗺️ Roadmap

- [ ] AI insights via LLM integration (OpenAI / Gemini API)
- [ ] SQL database connection support
- [ ] Multi-file comparison
- [ ] Automated PDF report generation
- [ ] Geospatial analysis for location data
- [ ] Saved dashboards and user sessions

---

<div align="center">

**Built with ❤️ using Streamlit & Plotly**

[⬆ Back to Top](#-universal-eda-explorer-v20)

</div>
