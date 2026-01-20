# 📈 Financial Stock Market Analysis

A comprehensive stock market analysis project comparing major **Credit Card Companies** and **Investment Banks** performance over 5 years.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.1-green.svg)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow.svg)

---

## 🎯 Project Overview

This project analyzes and compares the stock performance of 6 major financial companies:

| Symbol | Company | Sector |
|--------|---------|--------|
| **V** | Visa Inc. | Credit Card |
| **MA** | Mastercard Inc. | Credit Card |
| **AXP** | American Express | Credit Card |
| **COF** | Capital One Financial | Credit Card |
| **JPM** | JP Morgan Chase | Banking |
| **GS** | Goldman Sachs | Investment Banking |

---

## 🛠️ Tech Stack

- **Python** - Core programming language
- **Pandas & NumPy** - Data manipulation and analysis
- **Matplotlib & Seaborn** - Data visualization
- **yfinance** - Stock data API
- **SQLite** - Database for SQL queries
- **Power BI** - Interactive dashboard

---

## 📁 Project Structure

```
├── data/
│   ├── raw/                    # Raw downloaded stock data
│   └── processed/              # Cleaned data for analysis
├── notebooks/
│   └── stock_analysis.ipynb    # Jupyter notebook analysis
├── src/
│   ├── data_fetcher.py         # Download stock data
│   ├── data_processor.py       # Clean & transform data
│   └── analyzer.py             # Analysis functions
├── sql/
│   └── queries.sql             # SQL analysis queries
├── visualizations/             # Generated charts
├── powerbi/
│   └── README.md               # Power BI setup instructions
├── stock_analysis.py           # Main analysis script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
# Navigate to project directory
cd Project-2

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Analysis
```bash
# Run the complete analysis
python stock_analysis.py
```

### 3. Explore Jupyter Notebook
```bash
jupyter notebook notebooks/stock_analysis.ipynb
```

---

## 📊 Key Analysis Features

### Metrics Calculated
- ✅ Daily & Monthly Returns
- ✅ Cumulative Returns
- ✅ Volatility (Standard Deviation)
- ✅ Sharpe Ratio (Risk-Adjusted Returns)
- ✅ 50-day & 200-day Moving Averages
- ✅ Stock Correlation Matrix
- ✅ Year-over-Year Performance

### Visualizations Generated
- 📈 Stock Price Trends
- 📊 Returns Comparison Bar Chart
- 📉 Volatility Box Plot
- 🔥 Correlation Heatmap
- 📈 Moving Average Crossovers

---

## 💡 Key Findings

*Run the analysis to generate insights!*

After running `python stock_analysis.py`, check the `reports/` folder for detailed findings.

---

## 📈 Power BI Dashboard

See `powerbi/README.md` for instructions on building the interactive dashboard.

---

## 🔧 SQL Queries

The project includes SQL queries for analysis. Data is stored in SQLite database at `data/stocks.db`.

Example queries in `sql/queries.sql`:
- Top performing stocks by year
- Monthly average returns
- Volatility rankings

---

## 📝 Skills Demonstrated

| Skill | Application |
|-------|-------------|
| **Python** | Core scripting and automation |
| **Pandas** | Data cleaning, transformation, aggregation |
| **NumPy** | Statistical calculations |
| **SQL** | Data querying and analysis |
| **Matplotlib** | Static visualizations |
| **Power BI** | Interactive dashboards |
| **Financial Analysis** | Domain knowledge |

---

## 👤 Author

*Your Name*

---

## 📜 License

This project is for educational and portfolio purposes.
