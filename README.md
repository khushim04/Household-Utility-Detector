# 🏠 Household Electricity & Water Wastage Detector

**An AI-powered household utility monitoring system for electricity and water consumption analysis, anomaly detection, forecasting, and intelligent recommendations.**

---

## 📌 Overview

The **Household Electricity & Water Wastage Detector** is a Python-based web application built using Streamlit. It helps households monitor electricity and water consumption, identify unusual usage patterns, analyze appliance-level electricity consumption, and understand potential utility wastage.

The application provides three operating modes:

- **Electricity Mode:** Analyze household electricity consumption.
- **Water Mode:** Analyze household water consumption.
- **Both Mode:** Monitor electricity and water consumption together.

It combines statistical analytics, consumption forecasting, OCR-based bill extraction, and an AI-powered utility auditing system to provide understandable insights and practical recommendations.

## 🎯 Objectives

- Monitor household electricity and water consumption.
- Detect unusual or excessive utility consumption.
- Analyze electricity consumption at the appliance level.
- Forecast future utility consumption.
- Generate AI-powered recommendations to reduce wastage.
- Provide an interactive and user-friendly monitoring dashboard.

## ✨ Key Features

### 1. Multiple Utility Modes

Users can select Electricity, Water, or Both modes. The dashboard dynamically displays relevant sections according to the selected utility.

### 2. Manual Data Input

- Enter household utility consumption details.
- Add daily meter readings.
- Provide appliance usage information.
- Review and save household consumption data.

### 3. Bill Upload and OCR

- Upload electricity or water bills.
- Supports PDF, JPG, JPEG, and PNG formats.
- Extract bill text using Tesseract OCR and PyTesseract.
- Review and manually correct extracted information before saving.
- Maintain uploaded bill records separately from daily meter readings.

### 4. Appliance-Level Consumption Analysis

- Estimate electricity consumption by individual appliances.
- Identify appliances contributing the most to overall electricity usage.
- Analyze appliance-wise consumption patterns.
- Help households understand where electricity is being consumed.

*Appliance analysis depends on the accuracy and completeness of user-provided information.*

### 5. Interactive Dashboard

- Display electricity and water consumption summaries.
- Visualize daily consumption patterns.
- Compare utility usage through interactive charts.
- Present relevant analytics according to the selected utility mode.

### 6. Anomaly Detection

Uses the **Interquartile Range (IQR)** statistical method to identify unusually high or low consumption readings.

**Formulas:**

```text
IQR = Q3 - Q1

Upper Bound = Q3 + 1.5 × IQR

Lower Bound = Q1 - 1.5 × IQR
```

Readings outside these boundaries are flagged as potential anomalies for further investigation.

### 7. Consumption Forecasting

- Uses a 7-day moving-average approach.
- Estimates consumption for the next seven days.
- Identifies possible future consumption trends.
- Helps households understand expected utility requirements.

### 8. AI-Powered Utility Audit

Uses **LangGraph and an OpenAI language model** to generate understandable household utility audit reports.

The AI auditor considers:

- Utility consumption summaries.
- Appliance consumption summaries.
- Anomaly detection results.
- Consumption forecasts.
- Selected utility mode.
- Preferred report language.

It generates:

- Consumption insights.
- Potential wastage findings.
- Unusual usage observations.
- Practical electricity and water-saving recommendations.

**Supported report languages:** English and Hindi.

A fallback reporting mechanism is also available when the OpenAI service cannot be accessed.

---

## ⚙️ How It Works

1. Open the Streamlit application.
2. Select Electricity, Water, or Both mode.
3. Enter household utility information or upload a bill.
4. Extract information from uploaded bills using OCR.
5. Review and correct extracted values.
6. Process available consumption data.
7. Perform appliance-level electricity analysis where applicable.
8. Detect unusual consumption using IQR.
9. Forecast upcoming consumption using a 7-day moving average.
10. Pass analytical results to the LangGraph AI auditor.
11. Generate a utility audit report with findings and recommendations.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data processing and analysis |
| Plotly Express | Interactive visualizations |
| PyTesseract | Python interface for OCR |
| Tesseract OCR | Bill text extraction |
| LangGraph | AI workflow orchestration |
| LangChain OpenAI | OpenAI model integration |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

```text
Household-Utility-Detector/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── data/
│   └── raw/
│       ├── daily_utility.csv
│       └── appliance_usage.csv
│
└── src/
    ├── agent/
    │   ├── recommendations.py
    │   └── workflow.py
    │
    └── analytics/
        ├── consumption.py
        ├── anomaly.py
        └── forecasting.py
```

### Main Files and Modules

| File | Description |
|---|---|
| `app.py` | Main Streamlit application and user interface |
| `consumption.py` | Utility consumption calculations and summaries |
| `anomaly.py` | IQR-based anomaly detection |
| `forecasting.py` | Seven-day consumption forecasting |
| `recommendations.py` | AI audit prompt construction |
| `workflow.py` | LangGraph AI audit workflow |
| `daily_utility.csv` | Daily household utility data |
| `appliance_usage.csv` | Appliance usage information |
| `requirements.txt` | Project dependencies |
| `.env` | Environment variables and API configuration |

## 📊 Analytics and Methodology

### Anomaly Detection — Interquartile Range (IQR)

The application uses the IQR statistical method to identify consumption readings that significantly differ from the distribution of available historical data.

The method calculates:

- Q1: First quartile (25th percentile).
- Q3: Third quartile (75th percentile).
- IQR: Difference between Q3 and Q1.

Readings below the lower boundary or above the upper boundary are identified as potential anomalies.

### Consumption Forecasting — Moving Average

The application uses a seven-day moving average to estimate upcoming consumption.

The average is calculated using recent consumption readings:

```text
Moving Average = Sum of Recent 7 Readings / 7
```

This provides a simple baseline forecast based on recent usage patterns.

## 🤖 AI Auditor Architecture

The AI auditing system is implemented using LangGraph to coordinate the utility analysis and recommendation workflow.

### Workflow Inputs

The AI auditor receives:

- `utility_summary`
- `appliance_summary`
- `anomaly_summary`
- `forecast_summary`
- `language`
- `utility_mode`
- `audit_prompt`

### Workflow Diagram

```text
       Household Data
              |
              v
      Consumption Analysis
              |
              v
       Appliance Analysis
              |
              v
       Anomaly Detection
              |
              v
      Consumption Forecast
              |
              v
       LangGraph AI Auditor
              |
              v
          Audit Report
              |
              v
       AI Recommendations
```

The generated report presents consumption insights and practical recommendations in English or Hindi.

## 🚀 Installation and Setup

### Prerequisites

Before installing the project, ensure that you have:

- Python 3.12 (recommended)
- pip package manager
- Git
- Tesseract OCR
- OpenAI API key (optional, for AI-powered reports)

### 1. Clone the Repository

```bash
git clone https://github.com/khushim04/Household-Utility-Detector.git
```

Navigate to the project directory:

```bash
cd Household-Utility-Detector
```

### 2. Create a Virtual Environment

For Windows PowerShell:

```powershell
py -3.12 -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Configure Tesseract OCR

Install Tesseract OCR on your system.

For a standard Windows installation, the executable path is:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If Tesseract is installed in a different directory, update its executable path in `app.py`.

## ▶️ Running the Application

After installing the dependencies and activating the virtual environment, execute:

```bash
python -m streamlit run app.py
```

The Streamlit application will start locally and display a URL in the terminal.

Open the provided URL in your browser to access the household utility monitoring dashboard.

## 🔐 Environment and Security

- Store API credentials in the `.env` file.
- Add `.env` and `.venv/` to `.gitignore`.
- Never commit API keys or confidential information.
- Verify uploaded bill information before saving it.

## ⚠️ Limitations

- OCR may not correctly identify every field in uploaded bills.
- Extracted bill information requires manual verification.
- Appliance consumption depends on the accuracy of user-provided information.
- IQR-based anomaly detection identifies statistical outliers but cannot establish their actual cause.
- Moving-average forecasting provides estimates rather than guaranteed predictions.
- AI-generated recommendations should be verified against original consumption data.
- Demonstration data and estimated costs should not be treated as actual utility-provider records.

## 🔮 Future Enhancements

- Improved OCR-based bill information extraction.
- Advanced consumption forecasting models.
- Household-specific electricity and water tariffs.
- More detailed appliance-level wastage analysis.
- Historical household consumption comparisons.
- Automated alerts for unusual consumption.
- Enhanced data visualization and reporting.
- Comprehensive testing and deployment.
- Integration with smart electricity and water meters for real-time monitoring.

## 👩‍💻 Author

**Khushi Malvi**

Integrated M.Tech in Artificial Intelligence and Data Science  
School of Data Science and Forecasting  
Devi Ahilya Vishwavidyalaya (DAVV), Indore

## 📌 Disclaimer

This project is developed for educational and demonstration purposes. Consumption analysis, anomaly detection, forecasts, estimated costs, and AI-generated recommendations depend on the quality of the available input data.

The results are informational estimates and should not be considered official utility warnings or professional energy and water audits.

---

**If you find this project useful, consider giving the repository a ⭐ on GitHub!**
