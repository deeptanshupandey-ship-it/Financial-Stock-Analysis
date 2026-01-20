"""
Analyzer Module
Contains functions for financial analysis and visualization.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys
from datetime import datetime

# Fix console encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass

# Set style for all plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")


class StockAnalyzer:
    """
    Comprehensive stock analysis class with visualization capabilities.
    """
    
    def __init__(self, df: pd.DataFrame, output_dir: str = 'visualizations'):
        """
        Initialize analyzer with processed stock data.
        
        Args:
            df: Processed stock DataFrame
            output_dir: Directory to save visualizations
        """
        self.df = df.copy()
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.output_dir = output_dir
        self.symbols = self.df['Symbol'].unique()
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Color mapping for consistent visualization
        self.colors = {
            'V': '#1A1F71',      # Visa Blue
            'MA': '#EB001B',     # Mastercard Red
            'AXP': '#006FCF',    # Amex Blue
            'COF': '#FF6B00',    # Capital One Orange
            'JPM': '#117ACA',    # JPM Blue
            'GS': '#7399C6'      # Goldman Light Blue
        }
    
    def plot_stock_prices(self, figsize=(14, 8)):
        """Plot historical stock prices for all companies."""
        print("[>] Creating stock price chart...")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        for symbol in self.symbols:
            stock_data = self.df[self.df['Symbol'] == symbol]
            company = stock_data['Company'].iloc[0]
            color = self.colors.get(symbol, None)
            ax.plot(stock_data['Date'], stock_data['Close'], 
                   label=f"{symbol} - {company}", linewidth=2, color=color)
        
        ax.set_title('Stock Price Comparison: Credit Card & Banking Sector', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Stock Price (USD)', fontsize=12)
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        # Format y-axis as currency
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'stock_prices.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_normalized_prices(self, figsize=(14, 8)):
        """Plot normalized prices (base 100) for comparison."""
        print("[>] Creating normalized price chart...")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        for symbol in self.symbols:
            stock_data = self.df[self.df['Symbol'] == symbol].copy()
            company = stock_data['Company'].iloc[0]
            # Normalize to 100
            stock_data['Normalized'] = (stock_data['Close'] / stock_data['Close'].iloc[0]) * 100
            color = self.colors.get(symbol, None)
            ax.plot(stock_data['Date'], stock_data['Normalized'], 
                   label=f"{symbol}", linewidth=2, color=color)
        
        ax.axhline(y=100, color='gray', linestyle='--', alpha=0.5, label='Starting Point')
        ax.set_title('Normalized Stock Performance (Base = 100)', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Normalized Price', fontsize=12)
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'normalized_prices.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_cumulative_returns(self, figsize=(14, 8)):
        """Plot cumulative returns over time."""
        print("[>] Creating cumulative returns chart...")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        for symbol in self.symbols:
            stock_data = self.df[self.df['Symbol'] == symbol]
            color = self.colors.get(symbol, None)
            ax.plot(stock_data['Date'], stock_data['Cumulative_Return'], 
                   label=symbol, linewidth=2, color=color)
        
        ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
        ax.set_title('Cumulative Returns Over Time', fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Cumulative Return (%)', fontsize=12)
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        # Format y-axis as percentage
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.0f}%'))
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'cumulative_returns.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_volatility_comparison(self, figsize=(12, 6)):
        """Plot volatility comparison as box plot."""
        print("[>] Creating volatility comparison chart...")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        # Prepare data for boxplot
        volatility_data = []
        labels = []
        colors_list = []
        
        for symbol in self.symbols:
            stock_data = self.df[self.df['Symbol'] == symbol]
            volatility_data.append(stock_data['Daily_Return'].dropna())
            labels.append(symbol)
            colors_list.append(self.colors.get(symbol, '#333333'))
        
        bp = ax.boxplot(volatility_data, labels=labels, patch_artist=True)
        
        # Color the boxes
        for patch, color in zip(bp['boxes'], colors_list):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_title('Daily Return Volatility Comparison', fontsize=16, fontweight='bold')
        ax.set_xlabel('Company', fontsize=12)
        ax.set_ylabel('Daily Return (%)', fontsize=12)
        ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'volatility_comparison.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_correlation_heatmap(self, figsize=(10, 8)):
        """Plot correlation matrix heatmap."""
        print("[>] Creating correlation heatmap...")
        
        # Pivot data to get returns by symbol
        pivot_df = self.df.pivot_table(
            index='Date', columns='Symbol', values='Daily_Return'
        )
        
        # Calculate correlation
        corr_matrix = pivot_df.corr()
        
        fig, ax = plt.subplots(figsize=figsize)
        
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
        
        sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', 
                   cmap='RdYlGn', center=0, square=True,
                   linewidths=2, cbar_kws={"shrink": 0.8},
                   ax=ax, vmin=-1, vmax=1)
        
        ax.set_title('Stock Return Correlation Matrix', fontsize=16, fontweight='bold')
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'correlation_heatmap.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_moving_averages(self, symbol: str = 'AXP', figsize=(14, 8)):
        """Plot price with moving averages for a specific stock."""
        print(f"[>] Creating moving average chart for {symbol}...")
        
        stock_data = self.df[self.df['Symbol'] == symbol].copy()
        company = stock_data['Company'].iloc[0]
        
        fig, ax = plt.subplots(figsize=figsize)
        
        ax.plot(stock_data['Date'], stock_data['Close'], 
               label='Close Price', linewidth=1.5, color='#333333', alpha=0.8)
        ax.plot(stock_data['Date'], stock_data['SMA_20'], 
               label='20-Day SMA', linewidth=1.5, linestyle='--', color='#FFD700')
        ax.plot(stock_data['Date'], stock_data['SMA_50'], 
               label='50-Day SMA', linewidth=1.5, linestyle='--', color='#FF6B6B')
        ax.plot(stock_data['Date'], stock_data['SMA_200'], 
               label='200-Day SMA', linewidth=2, linestyle='-', color='#4ECDC4')
        
        ax.set_title(f'{symbol} - {company}: Price with Moving Averages', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Price (USD)', fontsize=12)
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, f'moving_averages_{symbol}.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_yearly_returns(self, figsize=(14, 8)):
        """Plot yearly returns as grouped bar chart."""
        print("[>] Creating yearly returns chart...")
        
        # Calculate yearly returns
        yearly_returns = self.df.groupby(['Symbol', 'Year']).agg({
            'Close': ['first', 'last']
        })
        yearly_returns.columns = ['Year_Open', 'Year_Close']
        yearly_returns['Return'] = ((yearly_returns['Year_Close'] / 
                                     yearly_returns['Year_Open'] - 1) * 100).round(2)
        yearly_returns = yearly_returns.reset_index()
        
        fig, ax = plt.subplots(figsize=figsize)
        
        years = sorted(yearly_returns['Year'].unique())
        x = np.arange(len(years))
        width = 0.12
        multiplier = 0
        
        for symbol in self.symbols:
            symbol_data = yearly_returns[yearly_returns['Symbol'] == symbol]
            returns = [symbol_data[symbol_data['Year'] == year]['Return'].values[0] 
                      if year in symbol_data['Year'].values else 0 for year in years]
            
            offset = width * multiplier
            color = self.colors.get(symbol, None)
            bars = ax.bar(x + offset, returns, width, label=symbol, color=color, alpha=0.8)
            multiplier += 1
        
        ax.axhline(y=0, color='gray', linestyle='-', alpha=0.5)
        ax.set_title('Year-over-Year Stock Returns', fontsize=16, fontweight='bold')
        ax.set_xlabel('Year', fontsize=12)
        ax.set_ylabel('Annual Return (%)', fontsize=12)
        ax.set_xticks(x + width * 2.5)
        ax.set_xticklabels(years)
        ax.legend(loc='upper right', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y')
        
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.0f}%'))
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'yearly_returns.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def plot_sharpe_ratio(self, figsize=(12, 6)):
        """Plot Sharpe Ratio comparison."""
        print("[>] Creating Sharpe Ratio chart...")
        
        # Calculate Sharpe Ratio for each stock
        risk_free_rate = 0.02 / 252  # Daily risk-free rate (approx 2% annual)
        
        sharpe_data = []
        for symbol in self.symbols:
            stock_data = self.df[self.df['Symbol'] == symbol]
            avg_return = stock_data['Daily_Return'].mean() / 100
            std_return = stock_data['Daily_Return'].std() / 100
            sharpe = (avg_return - risk_free_rate) / std_return * np.sqrt(252)  # Annualized
            sharpe_data.append({
                'Symbol': symbol,
                'Company': stock_data['Company'].iloc[0],
                'Sharpe_Ratio': round(sharpe, 3)
            })
        
        sharpe_df = pd.DataFrame(sharpe_data).sort_values('Sharpe_Ratio', ascending=True)
        
        fig, ax = plt.subplots(figsize=figsize)
        
        colors = [self.colors.get(s, '#333333') for s in sharpe_df['Symbol']]
        bars = ax.barh(sharpe_df['Symbol'], sharpe_df['Sharpe_Ratio'], color=colors, alpha=0.8)
        
        # Add value labels
        for bar, val in zip(bars, sharpe_df['Sharpe_Ratio']):
            ax.text(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2,
                   f'{val:.2f}', va='center', fontsize=11, fontweight='bold')
        
        ax.axvline(x=0, color='gray', linestyle='-', alpha=0.5)
        ax.set_title('Risk-Adjusted Returns: Sharpe Ratio Comparison', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Sharpe Ratio (Annualized)', fontsize=12)
        ax.set_ylabel('Company', fontsize=12)
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'sharpe_ratio.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"[+] Saved: {filepath}")
        return filepath
    
    def generate_all_visualizations(self):
        """Generate all analysis visualizations."""
        print("=" * 60)
        print("Generating All Visualizations")
        print("=" * 60)
        
        charts = []
        charts.append(self.plot_stock_prices())
        charts.append(self.plot_normalized_prices())
        charts.append(self.plot_cumulative_returns())
        charts.append(self.plot_volatility_comparison())
        charts.append(self.plot_correlation_heatmap())
        charts.append(self.plot_moving_averages('AXP'))  # American Express
        charts.append(self.plot_moving_averages('JPM'))  # JP Morgan
        charts.append(self.plot_yearly_returns())
        charts.append(self.plot_sharpe_ratio())
        
        print("=" * 60)
        print(f"[+] Generated {len(charts)} visualizations")
        print("=" * 60)
        
        return charts


def calculate_portfolio_metrics(df: pd.DataFrame) -> dict:
    """
    Calculate portfolio-level metrics.
    
    Args:
        df: Processed stock DataFrame
        
    Returns:
        Dictionary with portfolio metrics
    """
    metrics = {}
    
    for symbol in df['Symbol'].unique():
        stock_data = df[df['Symbol'] == symbol]
        company = stock_data['Company'].iloc[0]
        
        # Basic metrics
        start_price = stock_data['Close'].iloc[0]
        end_price = stock_data['Close'].iloc[-1]
        total_return = ((end_price / start_price) - 1) * 100
        
        # Risk metrics
        daily_returns = stock_data['Daily_Return'].dropna()
        avg_daily_return = daily_returns.mean()
        volatility = daily_returns.std()
        
        # Sharpe Ratio (annualized, assuming 2% risk-free rate)
        risk_free_daily = 0.02 / 252
        sharpe = (avg_daily_return/100 - risk_free_daily) / (volatility/100) * np.sqrt(252)
        
        # Max Drawdown
        cumulative = (1 + daily_returns/100).cumprod()
        running_max = cumulative.cummax()
        drawdown = (cumulative - running_max) / running_max
        max_drawdown = drawdown.min() * 100
        
        metrics[symbol] = {
            'Company': company,
            'Start_Price': round(start_price, 2),
            'End_Price': round(end_price, 2),
            'Total_Return_%': round(total_return, 2),
            'Avg_Daily_Return_%': round(avg_daily_return, 4),
            'Volatility_%': round(volatility, 4),
            'Sharpe_Ratio': round(sharpe, 3),
            'Max_Drawdown_%': round(max_drawdown, 2)
        }
    
    return metrics


# Main execution
if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(__file__))
    processed_path = os.path.join(base_dir, 'data', 'processed', 'stocks_processed.csv')
    output_dir = os.path.join(base_dir, 'visualizations')
    
    # Load processed data
    print(f"[>] Loading: {processed_path}")
    df = pd.read_csv(processed_path)
    
    # Create analyzer and generate visualizations
    analyzer = StockAnalyzer(df, output_dir)
    analyzer.generate_all_visualizations()
    
    # Calculate portfolio metrics
    print("\nPortfolio Metrics:")
    metrics = calculate_portfolio_metrics(df)
    for symbol, data in metrics.items():
        print(f"\n{symbol}:")
        for key, value in data.items():
            print(f"  {key}: {value}")
