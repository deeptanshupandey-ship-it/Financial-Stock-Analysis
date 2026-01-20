# Financial Stock Analysis Report

## Executive Summary

This report analyzes the stock performance of 6 major financial companies in the Credit Card and Banking sector over a 5-year period.

---

## Companies Analyzed

| Symbol | Company | Sector |
|--------|---------|--------|
| V | Visa Inc. | Credit Card |
| MA | Mastercard Inc. | Credit Card |
| AXP | American Express | Credit Card |
| COF | Capital One Financial | Credit Card |
| JPM | JP Morgan Chase | Banking |
| GS | Goldman Sachs | Investment Banking |

---

## Key Metrics Summary

| Symbol | Total Return | Sharpe Ratio | Max Drawdown | Volatility |
|--------|-------------|--------------|--------------|------------|
| AXP | 204.1% | 0.84 | -31.6% | 1.85% |
| COF | 141.0% | 0.62 | -50.4% | 2.20% |
| GS | 274.4% | 1.04 | -32.8% | 1.72% |
| JPM | 163.2% | 0.84 | -38.8% | 1.53% |
| MA | 66.0% | 0.46 | -28.2% | 1.52% |
| V | 66.0% | 0.47 | -28.6% | 1.43% |

---

## Key Findings

### Top Performers

1. **Highest Total Return**: GS (Goldman Sachs) with 274.4%
2. **Best Risk-Adjusted Return**: GS (Goldman Sachs) with Sharpe Ratio of 1.04
3. **Lowest Volatility**: V (Visa Inc.) with 1.43% daily volatility

### Sector Analysis

**Credit Card Companies (V, MA, AXP, COF)**:
- Dominated by digital payment trends
- Generally showed strong growth

**Banking Sector (JPM, GS)**:
- More sensitive to interest rate changes
- Performance varies with economic cycles

---

## Visualizations Generated

The following charts have been generated in the `visualizations/` folder:

1. `stock_prices.png` - Historical price comparison
2. `normalized_prices.png` - Normalized performance (Base 100)
3. `cumulative_returns.png` - Cumulative return over time
4. `volatility_comparison.png` - Daily return distribution
5. `correlation_heatmap.png` - Stock correlation matrix
6. `moving_averages_AXP.png` - American Express technical analysis
7. `moving_averages_JPM.png` - JP Morgan technical analysis
8. `yearly_returns.png` - Year-over-year returns
9. `sharpe_ratio.png` - Risk-adjusted return comparison

---

## Data Sources

- **Stock Data**: Yahoo Finance API (via yfinance)
- **Time Period**: 5 years of historical data
- **Metrics Calculated**: Daily returns, cumulative returns, moving averages, volatility, Sharpe ratio

---

## Technical Skills Demonstrated

- **Python**: Data pipeline automation
- **Pandas**: Data manipulation and analysis
- **NumPy**: Statistical calculations
- **Matplotlib/Seaborn**: Data visualization
- **SQL**: Database queries (SQLite)
- **Power BI**: Interactive dashboards (see powerbi/ folder)

---

*Report generated automatically by stock_analysis.py*
