# Datasheet: Big Tech & AI Financials — Daily Stock Prices & Fundamental Panel

## Motivation

**What is this dataset for?**
A financial time-series panel dataset tracking daily stock performance, trading volume, price volatility, and valuation fundamentals for 15 major Big Tech and Artificial Intelligence market leaders. Designed for time-series forecasting, algorithmic trading backtesting, portfolio risk analysis, and econometric modeling.

**Who created it and why?**
Created by Vedauv Rajkumar Leelavathi. Consolidates historical stock market price histories and firm-level fundamental metrics into a clean, analysis-ready panel for data scientists and quantitative researchers.

## Composition

**Files:**
- `daily_prices.csv`: Historical daily OHLCV stock prices and percentage returns.
- `company_fundamentals.csv`: Valuation metrics, industry classifications, market cap, and risk metrics (Beta).
- `merged_tech_panel.csv`: Consolidated daily panel joining price history with fundamental firm data.

**Scope:**
- **Entities:** 15 AI & Tech Companies (NVDA, MSFT, AAPL, GOOGL, AMZN, META, TSLA, AMD, AVGO, ORCL, INTC, CRM, PLTR, QCOM, ASML).
- **Timeframe:** January 2015 – October 2026.
- **Observations:** ~44,000 daily country-firm observations.

## Collection Process

**Source:** Sourced directly via the Yahoo Finance API (`yfinance`).
**Methodology:**
- Daily stock prices (Open, High, Low, Close, Volume) were retrieved for every active trading day between 2015 and 2026.
- Daily returns (`daily_return_pct`) were computed as percentage price changes from the prior trading day's closing price.
- Fundamental metrics were queried directly from firm balance sheet disclosures via Yahoo Finance.

## Uses

- **Time-Series Forecasting:** Train LSTM, GRU, ARIMA, Prophet, or XGBoost models to predict daily stock close prices or direction.
- **Portfolio Optimization:** Compute historical volatility, covariance matrices, and the Sharpe Ratio across tech assets.
- **Algorithmic Trading:** Test moving average crossover strategies, Bollinger Bands, and technical trading indicators.
- **Financial Econometrics:** Analyze stock sensitivity (Beta) during market shifts.

## Distribution

**License:** CC0 Public Domain 

## Maintenance

**Maintainer:** Vedauv Rajkumar Leelavathi
**Contact:** https://www.kaggle.com/vedauv