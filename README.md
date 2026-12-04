# 📊 PhonePe Pulse – Data Analytics & Visualization

**An End-to-End Data Analytics Project Using Python, Pandas, and Microsoft Power BI**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)
![Project](https://img.shields.io/badge/Project-Data%20Analytics-success)

## 📌 Project Overview

PhonePe Pulse – Data Analytics & Visualization is an end-to-end data analytics project focused on exploring digital payment transactions and user activity across India.

The project uses PhonePe Pulse datasets covering **2018–2022** to analyze transaction trends, payment categories, user activity, and geographical patterns across states and districts.

Python is used for data inspection, cleaning, preprocessing, and data modeling, while Microsoft Power BI is used to develop an interactive dashboard that presents key performance indicators and analytical insights.

## 🎯 Project Objectives

- Analyze digital payment transaction trends across different years and quarters.
- Explore transaction categories and payment behavior.
- Examine registered user activity and growth patterns.
- Compare transaction performance across Indian states and districts.
- Identify leading districts based on transaction activity and registered users.
- Develop an interactive Power BI dashboard for data-driven exploration.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Power BI Desktop | Interactive dashboard development |
| DAX | KPI calculations and analytical measures |
| Excel | Data quality reporting |

## 📂 Dataset Description

The project uses six PhonePe Pulse datasets:

| Dataset | Description |
|---|---|
| Aggregated Transactions | Transaction counts, amounts, and payment categories |
| Aggregated Users | User activity and device brand information |
| Map Transactions | State-wise and district-wise transaction information |
| Map Users | Registered user distribution across geographical regions |
| Top Transactions | Top-performing transaction regions |
| Top Users | Top regions based on registered users |

**Dataset Coverage:** 2018–2022

**Total Records Processed:** 51,442

## ⚙️ Project Methodology

### 1. Data Inspection
- Loaded the six datasets using Pandas.
- Examined dataset dimensions, column names, and data types.
- Checked missing values and duplicate records.
- Generated a data quality summary.

### 2. Data Cleaning and Preprocessing
- Handled missing and inconsistent data where applicable.
- Standardized datasets for analysis.
- Prepared cleaned CSV files.
- Exported the data quality report.

### 3. Data Modeling
- Created analytical model datasets using Python.
- Developed dimension tables for states, districts, and dates.
- Prepared the datasets for Power BI analysis.
- Established relationships between fact and dimension tables.

### 4. Dashboard Development
- Imported the prepared datasets into Power BI.
- Created DAX measures for key performance indicators.
- Developed charts and interactive slicers.
- Designed a consolidated analytics dashboard.

## 📈 Power BI Dashboard Features

The dashboard provides the following analytical views:

- **KPI Cards:** Total Transactions, Transaction Value, Average Transaction Value, Registered Users, and Year-over-Year Growth.
- **Quarterly Transaction Trends:** Examines transaction activity over time.
- **Transaction Category Analysis:** Compares transaction volumes across payment categories.
- **State-wise Analysis:** Compares transaction activity across states.
- **Top 10 District Analysis:** Highlights leading districts by transactions and registered users.
- **Interactive Slicers:** Supports filtering using available dimensions such as year, quarter, state, transaction type, brand, and district.

## 🔍 Key Analytical Areas

- Transaction volume and value analysis.
- Quarterly transaction growth patterns.
- Payment category distribution.
- State-level transaction comparisons.
- District-level transaction and user comparisons.
- Registered user activity analysis.

## 📁 Project Structure

```text
PhonePe-Pulse-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── inspect_data.py
│   ├── preprocess.py
│   └── create_model.py
│
├── outputs/
│   └── charts/
│
├── reports/
│   ├── Data_Quality_Report.xlsx
│   └── PhonePe_Pulse_Dashboard.pdf
│
├── dashboard/
│   └── PhonePe_Pulse_Analytics.pbix
│
├── .gitignore
└── README.md
```

## 🚀 How to Run the Project

### Prerequisites
- Python 3.11 or compatible version
- Visual Studio Code or another Python IDE
- Microsoft Power BI Desktop

### Step 1: Clone the Repository

```bash
git clone https://github.com/kukatireshmitha986-create/PhonePe-Pulse-Analytics.git
```

### Step 2: Navigate to the Project Directory

```bash
cd PhonePe-Pulse-Analytics
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

### Step 4: Inspect the Dataset

```bash
python src/inspect_data.py
```

### Step 5: Run Data Preprocessing

```bash
python src/preprocess.py
```

### Step 6: Create Analytical Data Models

```bash
python src/create_model.py
```

### Step 7: Open the Power BI Dashboard

Navigate to the `dashboard` folder and open:

`PhonePe_Pulse_Analytics.pbix`

## 📑 Project Deliverables

| Deliverable | File |
|---|---|
| Python source code | `src/` |
| Cleaned datasets | `data/processed/` |
| Data quality report | `reports/Data_Quality_Report.xlsx` |
| Dashboard PDF | `reports/PhonePe_Pulse_Dashboard.pdf` |
| Power BI dashboard | `dashboard/PhonePe_Pulse_Analytics.pbix` |

## ⚠️ Limitations

- The analysis is based on historical data from 2018 to 2022 and does not represent live transactions.
- Interactive map visuals were unavailable in the Power BI environment; state-wise and district-wise charts were used for geographical analysis.
- Dashboard filtering depends on the relationships and fields configured in the Power BI data model.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Data inspection and data quality assessment.
- Data cleaning and preprocessing using Python.
- Exploratory data analysis.
- Analytical data modeling.
- DAX measures and KPI development.
- Power BI dashboard design and visualization.
- Communicating analytical findings through data visualization.

## 👩‍💻 Author

**Reshmitha Kukati**

B.Tech – Artificial Intelligence and Data Science

**GitHub:** [kukatireshmitha986-create](https://github.com/kukatireshmitha986-create)

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.

**Project Category:** Data Analytics | Business Intelligence | Data Visualization
