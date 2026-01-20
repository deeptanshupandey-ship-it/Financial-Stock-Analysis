"""
Data Processor Module
Cleans, transforms, and prepares stock data for analysis.
Also handles SQLite database operations.
"""

import pandas as pd
import numpy as np
import sqlite3
import os
import sys
from datetime import datetime

# Fix console encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def clean_stock_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare raw stock data.
    
    Args:
        df: Raw stock DataFrame
        
    Returns:
        Cleaned DataFrame
    """
    print("[>] Cleaning stock data...")
    
    # Make a copy
    df_clean = df.copy()
    
    # Convert Date to datetime with UTC to handle mixed timezones
    df_clean['Date'] = pd.to_datetime(df_clean['Date'], utc=True)
    
    # Remove timezone info
    df_clean['Date'] = df_clean['Date'].dt.tz_localize(None)
    
    # Sort by symbol and date
    df_clean = df_clean.sort_values(['Symbol', 'Date']).reset_index(drop=True)
    
    # Handle missing values
    numeric_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
    for col in numeric_cols:
        if col in df_clean.columns:
            # Forward fill within each symbol
            df_clean[col] = df_clean.groupby('Symbol')[col].ffill()
    
    # Remove any remaining NaN rows
    df_clean = df_clean.dropna(subset=['Close'])
    
    # Add derived date columns for analysis
    df_clean['Year'] = df_clean['Date'].dt.year
    df_clean['Month'] = df_clean['Date'].dt.month
    df_clean['Month_Name'] = df_clean['Date'].dt.strftime('%B')
    df_clean['Quarter'] = df_clean['Date'].dt.quarter
    df_clean['Day_of_Week'] = df_clean['Date'].dt.day_name()
    df_clean['Week_of_Year'] = df_clean['Date'].dt.isocalendar().week
    
    print(f"[+] Cleaned data: {len(df_clean)} records")
    return df_clean


def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate various return metrics for stocks.
    
    Args:
        df: Cleaned stock DataFrame
        
    Returns:
        DataFrame with return calculations
    """
    print("[>] Calculating returns...")
    
    df_returns = df.copy()
    
    # Daily returns (percentage change)
    df_returns['Daily_Return'] = df_returns.groupby('Symbol')['Close'].pct_change() * 100
    
    # Cumulative returns from start
    df_returns['Cumulative_Return'] = df_returns.groupby('Symbol')['Close'].transform(
        lambda x: (x / x.iloc[0] - 1) * 100
    )
    
    # Log returns (more accurate for compounding)
    df_returns['Log_Return'] = df_returns.groupby('Symbol')['Close'].transform(
        lambda x: np.log(x / x.shift(1)) * 100
    )
    
    print("[+] Returns calculated")
    return df_returns


def calculate_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate moving averages for technical analysis.
    
    Args:
        df: Stock DataFrame
        
    Returns:
        DataFrame with moving averages
    """
    print("[>] Calculating moving averages...")
    
    df_ma = df.copy()
    
    # Simple Moving Averages
    df_ma['SMA_20'] = df_ma.groupby('Symbol')['Close'].transform(
        lambda x: x.rolling(window=20).mean()
    )
    df_ma['SMA_50'] = df_ma.groupby('Symbol')['Close'].transform(
        lambda x: x.rolling(window=50).mean()
    )
    df_ma['SMA_200'] = df_ma.groupby('Symbol')['Close'].transform(
        lambda x: x.rolling(window=200).mean()
    )
    
    # Exponential Moving Averages
    df_ma['EMA_20'] = df_ma.groupby('Symbol')['Close'].transform(
        lambda x: x.ewm(span=20, adjust=False).mean()
    )
    
    # Volatility (20-day rolling standard deviation)
    df_ma['Volatility_20'] = df_ma.groupby('Symbol')['Daily_Return'].transform(
        lambda x: x.rolling(window=20).std()
    )
    
    print("[+] Moving averages calculated")
    return df_ma


def create_summary_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create summary statistics for each stock.
    
    Args:
        df: Processed stock DataFrame
        
    Returns:
        Summary DataFrame
    """
    print("[>] Creating summary statistics...")
    
    summary = df.groupby('Symbol').agg({
        'Company': 'first',
        'Close': ['first', 'last', 'mean', 'min', 'max'],
        'Daily_Return': ['mean', 'std', 'min', 'max'],
        'Volume': 'mean',
        'Cumulative_Return': 'last'
    }).round(2)
    
    # Flatten column names
    summary.columns = ['Company', 'Start_Price', 'End_Price', 'Avg_Price', 
                       'Min_Price', 'Max_Price', 'Avg_Daily_Return', 
                       'Volatility', 'Min_Daily_Return', 'Max_Daily_Return',
                       'Avg_Volume', 'Total_Return']
    
    summary = summary.reset_index()
    
    # Calculate Sharpe Ratio (assuming risk-free rate of 2%)
    risk_free_rate = 2 / 252  # Daily risk-free rate
    summary['Sharpe_Ratio'] = (
        (summary['Avg_Daily_Return'] - risk_free_rate) / summary['Volatility']
    ).round(3)
    
    print("[+] Summary statistics created")
    return summary


def create_sqlite_database(df: pd.DataFrame, db_path: str):
    """
    Create SQLite database from stock data.
    
    Args:
        df: Processed stock DataFrame
        db_path: Path to SQLite database file
    """
    print(f"[>] Creating SQLite database: {db_path}")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    
    # Prepare data for SQL (convert datetime to string)
    df_sql = df.copy()
    df_sql['Date'] = df_sql['Date'].dt.strftime('%Y-%m-%d')
    
    # Write main stock data
    df_sql.to_sql('stock_prices', conn, if_exists='replace', index=False)
    
    # Create company reference table
    companies = df_sql[['Symbol', 'Company']].drop_duplicates()
    companies.to_sql('companies', conn, if_exists='replace', index=False)
    
    # Create monthly aggregates table
    monthly = df_sql.groupby(['Symbol', 'Company', 'Year', 'Month']).agg({
        'Close': ['first', 'last', 'mean', 'min', 'max'],
        'Volume': 'sum',
        'Daily_Return': 'mean'
    }).round(2)
    monthly.columns = ['Open_Price', 'Close_Price', 'Avg_Price', 'Low_Price', 
                       'High_Price', 'Total_Volume', 'Avg_Daily_Return']
    monthly = monthly.reset_index()
    monthly.to_sql('monthly_summary', conn, if_exists='replace', index=False)
    
    # Create yearly aggregates table
    yearly = df_sql.groupby(['Symbol', 'Company', 'Year']).agg({
        'Close': ['first', 'last'],
        'Daily_Return': ['mean', 'std'],
        'Volume': 'mean'
    }).round(2)
    yearly.columns = ['Year_Open', 'Year_Close', 'Avg_Return', 'Volatility', 'Avg_Volume']
    yearly['YoY_Return'] = ((yearly['Year_Close'] / yearly['Year_Open'] - 1) * 100).round(2)
    yearly = yearly.reset_index()
    yearly.to_sql('yearly_summary', conn, if_exists='replace', index=False)
    
    conn.close()
    print(f"[+] Database created with tables: stock_prices, companies, monthly_summary, yearly_summary")


def process_all_data(raw_data_path: str, processed_dir: str, db_path: str) -> dict:
    """
    Run complete data processing pipeline.
    
    Args:
        raw_data_path: Path to raw CSV file
        processed_dir: Directory for processed files
        db_path: Path for SQLite database
        
    Returns:
        Dictionary with processed DataFrames
    """
    print("=" * 60)
    print("Starting Data Processing Pipeline")
    print("=" * 60)
    
    # Load raw data
    print(f"[>] Loading: {raw_data_path}")
    df_raw = pd.read_csv(raw_data_path)
    print(f"[+] Loaded {len(df_raw)} records")
    
    # Clean data
    df_clean = clean_stock_data(df_raw)
    
    # Calculate returns
    df_returns = calculate_returns(df_clean)
    
    # Calculate moving averages
    df_final = calculate_moving_averages(df_returns)
    
    # Create summary statistics
    df_summary = create_summary_stats(df_final)
    
    # Save processed data
    os.makedirs(processed_dir, exist_ok=True)
    
    processed_path = os.path.join(processed_dir, 'stocks_processed.csv')
    df_final.to_csv(processed_path, index=False)
    print(f"[+] Saved: {processed_path}")
    
    summary_path = os.path.join(processed_dir, 'stocks_summary.csv')
    df_summary.to_csv(summary_path, index=False)
    print(f"[+] Saved: {summary_path}")
    
    # Create SQLite database
    create_sqlite_database(df_final, db_path)
    
    print("=" * 60)
    print("[+] Data Processing Complete!")
    print("=" * 60)
    
    return {
        'processed': df_final,
        'summary': df_summary
    }


# Main execution
if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(__file__))
    raw_path = os.path.join(base_dir, 'data', 'raw', 'all_stocks_raw.csv')
    processed_dir = os.path.join(base_dir, 'data', 'processed')
    db_path = os.path.join(base_dir, 'data', 'stocks.db')
    
    # Process data
    result = process_all_data(raw_path, processed_dir, db_path)
    
    # Print summary
    print("\nSummary Statistics:")
    print(result['summary'].to_string(index=False))
