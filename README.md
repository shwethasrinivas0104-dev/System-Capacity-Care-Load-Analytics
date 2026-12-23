# Healthcare Care Load Analytics

## Project Overview
This project analyzes healthcare care-load data for unaccompanied children.

## Objectives
- Analyze daily healthcare trends.
- Measure system capacity and care load.
- Identify changes in CBP and HHS care.
- Build an interactive Streamlit dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Statsmodels

## Project Structure
The project contains data, models, notebooks, reports, source code, tests, and visualizations.

## Status
Project development in progress.

## Dataset Overview

- Dataset: HHS Unaccompanied Alien Children Program
- Original records: 1,170
- Fully blank rows removed: 450
- Cleaned records: 720
- Dataset columns: 7
- Reporting period: January 2023 – December 2025

## Key Analysis

- Analyzed HHS care levels and CBP custody trends.
- Examined monthly transfers and discharges.
- Checked missing values, duplicate records and data quality.
- Compared baseline and Linear Regression forecasting models.

## Model Evaluation

| Model | MAE | RMSE |
|---|---:|---:|
| Baseline | 204.17 | 252.53 |
| Linear Regression | 645.87 | 791.76 |

The baseline model performed better on the historical test dataset.

## Dashboard Features

- Interactive Streamlit dashboard
- Healthcare and CBP trend visualizations
- Date-range filtering
- Key performance indicators
- Data quality summary
- Filtered CSV download

## How to Run

1. Install the required libraries:

```bash
pip install -r requirements.txt
```

2. Start the dashboard:

```bash
streamlit run dashboard/app.py
```

3. Open the local URL displayed in the terminal.

## Forecast Limitation

The selected baseline forecast assumes that the latest observed HHS care level remains constant. Actual future care levels may change. The forecast is a reference estimate, not a guaranteed outcome.


