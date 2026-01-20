"""
Data Fetcher Module
Downloads historical stock data for financial companies using yfinance API.
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import os
import sys

# Fix console encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

# Companies to analyze
COMPANIES = {
    'V': 'Visa Inc.',
    'MA': 'Mastercard Inc.',
    'AXP': 'American Express',
    'COF': 'Capital One Financial',
    'JPM': 'JP Morgan Chase',
    'GS': 'Goldman Sachs'
}

# Date range for analysis (5 years)
END_DATE = datetime.now()
START_DATE = END_DATE - timedelta(days=5*365)


def fetch_stock_data(symbol: str, start_date: datetime = START_DATE, 
                     end_date: datetime = END_DATE) -> pd.DataFrame:
    """
    Fetch historical stock data for a single company.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL')
        start_date: Start date for data
        end_date: End date for data
        
    Returns:
        DataFrame with OHLCV data
    """
    print(f"[>] Fetching data for {symbol} ({COMPANIES.get(symbol, 'Unknown')})...")
    
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(start=start_date, end=end_date)
        
        if df.empty:
            print(f"[!] No data found for {symbol}")
            return pd.DataFrame()
        
        # Add metadata columns
        df['Symbol'] = symbol
        df['Company'] = COMPANIES.get(symbol, 'Unknown')
        
        # Reset index to make Date a column
        df = df.reset_index()
        
        # Rename columns to be consistent
        df.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 
                      'Dividends', 'Stock_Splits', 'Symbol', 'Company']
        
        print(f"[+] Fetched {len(df)} records for {symbol}")
        return df
        
    except Exception as e:
        print(f"[X] Error fetching {symbol}: {str(e)}")
        return pd.DataFrame()


def fetch_all_stocks(output_dir: str = None) -> pd.DataFrame:
    """
    Fetch data for all companies and combine into single DataFrame.
    
    Args:
        output_dir: Directory to save individual CSV files (optional)
        
    Returns:
        Combined DataFrame with all stock data
    """
    print("=" * 60)
    print("Starting Stock Data Download")
    print("=" * 60)
    print(f"Date Range: {START_DATE.strftime('%Y-%m-%d')} to {END_DATE.strftime('%Y-%m-%d')}")
    print(f"Companies: {len(COMPANIES)}")
    print("=" * 60)
    
    all_data = []
    
    for symbol in COMPANIES.keys():
        df = fetch_stock_data(symbol)
        
        if not df.empty:
            all_data.append(df)
            
            # Save individual file if output_dir specified
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
                filepath = os.path.join(output_dir, f"{symbol}_raw.csv")
                df.to_csv(filepath, index=False)
                print(f"[+] Saved: {filepath}")
    
    if all_data:
        combined_df = pd.concat(all_data, ignore_index=True)
        print("=" * 60)
        print(f"[+] Total records fetched: {len(combined_df)}")
        print("=" * 60)
        return combined_df
    
    return pd.DataFrame()


def get_company_info(symbol: str) -> dict:
    """
    Get detailed company information.
    
    Args:
        symbol: Stock ticker symbol
        
    Returns:
        Dictionary with company info
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        return {
            'Symbol': symbol,
            'Name': info.get('longName', 'N/A'),
            'Sector': info.get('sector', 'N/A'),
            'Industry': info.get('industry', 'N/A'),
            'MarketCap': info.get('marketCap', 'N/A'),
            'Country': info.get('country', 'N/A')
        }
    except Exception as e:
        print(f"Error getting info for {symbol}: {e}")
        return {}


# Main execution
if __name__ == "__main__":
    # Create output directory
    raw_data_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
    
    # Fetch all stock data
    df = fetch_all_stocks(output_dir=raw_data_dir)
    
    # Save combined data
    if not df.empty:
        combined_path = os.path.join(raw_data_dir, 'all_stocks_raw.csv')
        df.to_csv(combined_path, index=False)
        print(f"\n[+] Combined data saved to: {combined_path}")
        
        # Print sample
        print("\nSample Data:")
        print(df.head(10))
