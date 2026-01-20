-- ============================================
-- Financial Stock Analysis SQL Queries
-- Database: stocks.db (SQLite)
-- ============================================

-- ============================================
-- BASIC QUERIES
-- ============================================

-- 1. View all companies
SELECT * FROM companies;

-- 2. Get total record count per company
SELECT 
    Symbol,
    Company,
    COUNT(*) as Record_Count
FROM stock_prices
GROUP BY Symbol
ORDER BY Record_Count DESC;

-- 3. Get date range of data
SELECT 
    MIN(Date) as Start_Date,
    MAX(Date) as End_Date,
    COUNT(DISTINCT Date) as Trading_Days
FROM stock_prices;


-- ============================================
-- PRICE ANALYSIS QUERIES
-- ============================================

-- 4. Latest stock prices
SELECT 
    Symbol,
    Company,
    Date,
    ROUND(Close, 2) as Close_Price,
    ROUND(Volume, 0) as Volume
FROM stock_prices
WHERE Date = (SELECT MAX(Date) FROM stock_prices)
ORDER BY Close_Price DESC;

-- 5. Stock price history for American Express (AXP)
SELECT 
    Date,
    ROUND(Open, 2) as Open,
    ROUND(High, 2) as High,
    ROUND(Low, 2) as Low,
    ROUND(Close, 2) as Close,
    Volume
FROM stock_prices
WHERE Symbol = 'AXP'
ORDER BY Date DESC
LIMIT 30;

-- 6. All-time high and low prices per stock
SELECT 
    Symbol,
    Company,
    ROUND(MIN(Close), 2) as All_Time_Low,
    ROUND(MAX(Close), 2) as All_Time_High,
    ROUND(MAX(Close) - MIN(Close), 2) as Price_Range
FROM stock_prices
GROUP BY Symbol
ORDER BY All_Time_High DESC;


-- ============================================
-- RETURN ANALYSIS QUERIES
-- ============================================

-- 7. Average daily returns by company
SELECT 
    Symbol,
    Company,
    ROUND(AVG(Daily_Return), 4) as Avg_Daily_Return,
    ROUND(AVG(Daily_Return) * 252, 2) as Est_Annual_Return
FROM stock_prices
GROUP BY Symbol
ORDER BY Avg_Daily_Return DESC;

-- 8. Best and worst daily returns
SELECT 
    Symbol,
    Date,
    ROUND(Daily_Return, 2) as Daily_Return,
    CASE 
        WHEN Daily_Return > 0 THEN 'Gain'
        ELSE 'Loss'
    END as Direction
FROM stock_prices
WHERE Daily_Return IS NOT NULL
ORDER BY Daily_Return DESC
LIMIT 10;

-- 9. Worst daily returns
SELECT 
    Symbol,
    Date,
    ROUND(Daily_Return, 2) as Daily_Return
FROM stock_prices
WHERE Daily_Return IS NOT NULL
ORDER BY Daily_Return ASC
LIMIT 10;


-- ============================================
-- VOLATILITY ANALYSIS QUERIES
-- ============================================

-- 10. Volatility (Standard Deviation) by company
SELECT 
    Symbol,
    Company,
    ROUND(AVG(Daily_Return), 4) as Avg_Return,
    COUNT(*) as Sample_Size
FROM stock_prices
GROUP BY Symbol
ORDER BY Avg_Return DESC;

-- 11. Monthly volatility trend
SELECT 
    Year,
    Month,
    Symbol,
    ROUND(AVG(Daily_Return), 4) as Avg_Return,
    COUNT(*) as Trading_Days
FROM stock_prices
GROUP BY Year, Month, Symbol
ORDER BY Year DESC, Month DESC, Symbol;


-- ============================================
-- YEARLY PERFORMANCE QUERIES
-- ============================================

-- 12. Year-over-Year returns
SELECT 
    Symbol,
    Company,
    Year,
    ROUND(Year_Open, 2) as Year_Open,
    ROUND(Year_Close, 2) as Year_Close,
    ROUND(YoY_Return, 2) as YoY_Return
FROM yearly_summary
ORDER BY Year DESC, YoY_Return DESC;

-- 13. Best performing stock each year
SELECT 
    Year,
    Symbol,
    Company,
    ROUND(YoY_Return, 2) as YoY_Return
FROM yearly_summary y1
WHERE YoY_Return = (
    SELECT MAX(YoY_Return) 
    FROM yearly_summary y2 
    WHERE y1.Year = y2.Year
)
ORDER BY Year DESC;

-- 14. Annual performance comparison
SELECT 
    Year,
    MAX(CASE WHEN Symbol = 'V' THEN ROUND(YoY_Return, 1) END) as Visa,
    MAX(CASE WHEN Symbol = 'MA' THEN ROUND(YoY_Return, 1) END) as Mastercard,
    MAX(CASE WHEN Symbol = 'AXP' THEN ROUND(YoY_Return, 1) END) as Amex,
    MAX(CASE WHEN Symbol = 'COF' THEN ROUND(YoY_Return, 1) END) as CapitalOne,
    MAX(CASE WHEN Symbol = 'JPM' THEN ROUND(YoY_Return, 1) END) as JPMorgan,
    MAX(CASE WHEN Symbol = 'GS' THEN ROUND(YoY_Return, 1) END) as Goldman
FROM yearly_summary
GROUP BY Year
ORDER BY Year;


-- ============================================
-- MONTHLY ANALYSIS QUERIES
-- ============================================

-- 15. Monthly performance summary
SELECT 
    Symbol,
    Year,
    Month,
    ROUND(Avg_Price, 2) as Avg_Price,
    ROUND(Avg_Daily_Return, 4) as Avg_Daily_Return
FROM monthly_summary
WHERE Year = 2024
ORDER BY Symbol, Month;

-- 16. Best performing months across all stocks
SELECT 
    Year,
    Month,
    Symbol,
    ROUND(Avg_Daily_Return * 100, 2) as Avg_Return_Pct
FROM monthly_summary
WHERE Avg_Daily_Return > 0
ORDER BY Avg_Daily_Return DESC
LIMIT 20;


-- ============================================
-- COMPARISON QUERIES
-- ============================================

-- 17. Credit Card vs Banking comparison
SELECT 
    CASE 
        WHEN Symbol IN ('V', 'MA', 'AXP', 'COF') THEN 'Credit Card'
        ELSE 'Banking'
    END as Sector,
    ROUND(AVG(Daily_Return), 4) as Avg_Daily_Return,
    COUNT(*) as Trading_Days
FROM stock_prices
GROUP BY Sector;

-- 18. American Express vs JP Morgan (Target Companies)
SELECT 
    Symbol,
    Company,
    ROUND(AVG(Close), 2) as Avg_Price,
    ROUND(AVG(Daily_Return), 4) as Avg_Return,
    ROUND(AVG(Volume), 0) as Avg_Volume
FROM stock_prices
WHERE Symbol IN ('AXP', 'JPM')
GROUP BY Symbol;


-- ============================================
-- VOLUME ANALYSIS QUERIES
-- ============================================

-- 19. Highest volume trading days
SELECT 
    Symbol,
    Date,
    Volume,
    ROUND(Daily_Return, 2) as Daily_Return
FROM stock_prices
ORDER BY Volume DESC
LIMIT 20;

-- 20. Average daily volume by company
SELECT 
    Symbol,
    Company,
    ROUND(AVG(Volume), 0) as Avg_Volume,
    ROUND(MAX(Volume), 0) as Max_Volume
FROM stock_prices
GROUP BY Symbol
ORDER BY Avg_Volume DESC;


-- ============================================
-- ADVANCED ANALYSIS QUERIES
-- ============================================

-- 21. Days with significant moves (>3% change)
SELECT 
    Symbol,
    Date,
    ROUND(Daily_Return, 2) as Daily_Return,
    ROUND(Close, 2) as Close_Price
FROM stock_prices
WHERE ABS(Daily_Return) > 3
ORDER BY Date DESC;

-- 22. Moving average crossover signals (requires SMA columns)
SELECT 
    Symbol,
    Date,
    ROUND(Close, 2) as Price,
    ROUND(SMA_50, 2) as SMA_50,
    ROUND(SMA_200, 2) as SMA_200,
    CASE 
        WHEN SMA_50 > SMA_200 THEN 'Bullish'
        ELSE 'Bearish'
    END as Signal
FROM stock_prices
WHERE SMA_50 IS NOT NULL AND SMA_200 IS NOT NULL
ORDER BY Date DESC
LIMIT 50;

-- 23. Cumulative returns at end of each year
SELECT 
    Symbol,
    Year,
    ROUND(Year_Close, 2) as Year_End_Price,
    ROUND(YoY_Return, 2) as Annual_Return
FROM yearly_summary
ORDER BY Symbol, Year;


-- ============================================
-- PORTFOLIO ANALYSIS QUERIES
-- ============================================

-- 24. Equal-weight portfolio daily return
SELECT 
    Date,
    ROUND(AVG(Daily_Return), 4) as Portfolio_Return
FROM stock_prices
WHERE Daily_Return IS NOT NULL
GROUP BY Date
ORDER BY Date;

-- 25. Portfolio summary statistics
SELECT 
    'Equal Weight Portfolio' as Portfolio,
    ROUND(AVG(Daily_Return), 4) as Avg_Daily_Return,
    COUNT(DISTINCT Date) as Trading_Days
FROM stock_prices
WHERE Daily_Return IS NOT NULL;
