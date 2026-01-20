"""
Financial Stock Market Analysis
Main script that orchestrates the complete analysis pipeline.

Analyzes 6 major Credit Card and Banking companies:
- Visa (V)
- Mastercard (MA)
- American Express (AXP)
- Capital One Financial (COF)
- JP Morgan Chase (JPM)
- Goldman Sachs (GS)

Author: [Your Name]
"""

import os
import sys

# Fix console encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_fetcher import fetch_all_stocks, COMPANIES
from data_processor import process_all_data
from analyzer import StockAnalyzer, calculate_portfolio_metrics
import pandas as pd


def create_directory_structure():
    """Create project directory structure."""
    base_dir = os.path.dirname(__file__)
    
    directories = [
        'data/raw',
        'data/processed',
        'visualizations',
        'reports',
        'sql',
        'notebooks'
    ]
    
    for dir_path in directories:
        full_path = os.path.join(base_dir, dir_path)
        os.makedirs(full_path, exist_ok=True)
        print(f"[+] Created: {dir_path}/")


def generate_report(metrics: dict, output_path: str):
    """Generate analysis report in Markdown format."""
    
    report = """# Financial Stock Analysis Report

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
"""
    
    # Add metrics for each company
    for symbol, data in sorted(metrics.items()):
        report += f"| {symbol} | {data['Total_Return_%']:.1f}% | {data['Sharpe_Ratio']:.2f} | {data['Max_Drawdown_%']:.1f}% | {data['Volatility_%']:.2f}% |\n"
    
    # Find best performers
    best_return = max(metrics.items(), key=lambda x: x[1]['Total_Return_%'])
    best_sharpe = max(metrics.items(), key=lambda x: x[1]['Sharpe_Ratio'])
    lowest_volatility = min(metrics.items(), key=lambda x: x[1]['Volatility_%'])
    
    report += f"""
---

## Key Findings

### Top Performers

1. **Highest Total Return**: {best_return[0]} ({best_return[1]['Company']}) with {best_return[1]['Total_Return_%']:.1f}%
2. **Best Risk-Adjusted Return**: {best_sharpe[0]} ({best_sharpe[1]['Company']}) with Sharpe Ratio of {best_sharpe[1]['Sharpe_Ratio']:.2f}
3. **Lowest Volatility**: {lowest_volatility[0]} ({lowest_volatility[1]['Company']}) with {lowest_volatility[1]['Volatility_%']:.2f}% daily volatility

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
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"[+] Report saved: {output_path}")


def main():
    """Main execution function."""
    print("=" * 70)
    print("  FINANCIAL STOCK MARKET ANALYSIS")
    print("  Credit Card & Banking Sector Comparison")
    print("=" * 70)
    
    # Define paths
    base_dir = os.path.dirname(__file__)
    raw_dir = os.path.join(base_dir, 'data', 'raw')
    processed_dir = os.path.join(base_dir, 'data', 'processed')
    db_path = os.path.join(base_dir, 'data', 'stocks.db')
    viz_dir = os.path.join(base_dir, 'visualizations')
    report_path = os.path.join(base_dir, 'reports', 'analysis_report.md')
    
    # Step 1: Create directory structure
    print("\n[Step 1] Creating directory structure...")
    create_directory_structure()
    
    # Step 2: Fetch stock data
    print("\n[Step 2] Fetching stock data...")
    df_raw = fetch_all_stocks(output_dir=raw_dir)
    
    if df_raw.empty:
        print("[ERROR] No data fetched. Please check your internet connection.")
        return
    
    # Save combined raw data
    raw_combined_path = os.path.join(raw_dir, 'all_stocks_raw.csv')
    df_raw.to_csv(raw_combined_path, index=False)
    print(f"[+] Saved combined raw data: {raw_combined_path}")
    
    # Step 3: Process data
    print("\n[Step 3] Processing data...")
    result = process_all_data(raw_combined_path, processed_dir, db_path)
    
    # Step 4: Generate visualizations
    print("\n[Step 4] Generating visualizations...")
    analyzer = StockAnalyzer(result['processed'], viz_dir)
    analyzer.generate_all_visualizations()
    
    # Step 5: Calculate metrics and generate report
    print("\n[Step 5] Calculating metrics and generating report...")
    metrics = calculate_portfolio_metrics(result['processed'])
    generate_report(metrics, report_path)
    
    # Print summary
    print("\n" + "=" * 70)
    print("  ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\nSummary:")
    print(f"  - Companies analyzed: {len(COMPANIES)}")
    print(f"  - Total records: {len(result['processed']):,}")
    print(f"  - Visualizations: {viz_dir}")
    print(f"  - Database: {db_path}")
    print(f"  - Report: {report_path}")
    
    print("\nQuick Results:\n")
    print("-" * 65)
    print(f"{'Symbol':<8} {'Company':<20} {'Return':<12} {'Sharpe':<10}")
    print("-" * 65)
    
    for symbol, data in sorted(metrics.items(), key=lambda x: x[1]['Total_Return_%'], reverse=True):
        print(f"{symbol:<8} {data['Company']:<20} {data['Total_Return_%']:>8.1f}%    {data['Sharpe_Ratio']:>6.2f}")
    
    print("-" * 65)
    print("\nYour analysis is ready! Check the visualizations and report folders.")
    print("For Power BI dashboard, see: powerbi/README.md")


if __name__ == "__main__":
    main()
