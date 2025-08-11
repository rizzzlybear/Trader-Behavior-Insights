# Sentiment-Trader Performance Analysis

## Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear/Greed Index) and trader performance using historical data from Hyperliquid. The analysis covers 184,263 trades across 32 unique traders from March 2023 to February 2025.

## Project Structure

```
Primetrade/
├── data/                           # Downloaded datasets
│   ├── historical_trader_data.csv  # Hyperliquid trader data
│   └── fear_greed_index.csv        # Bitcoin Fear/Greed Index
├── download_datasets.py            # Script to download datasets
├── explore_data.py                 # Data exploration script
├── sentiment_trader_analysis.py    # Main analysis script
├── advanced_analysis.py            # Advanced insights analysis
├── analysis_summary.md             # Summary of key findings
├── comprehensive_report.md         # Detailed analysis report
├── sentiment_trader_analysis.html  # Interactive dashboard
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Key Findings

### Market Sentiment Performance
- **Best Performing**: Greed ($87.89 avg PnL)
- **Worst Performing**: Neutral ($22.23 avg PnL)
- **Highest Volume**: Fear ($704M total volume)
- **Best Risk-Adjusted**: Extreme Greed (Sharpe: 0.083)

### Top Performing Traders
1. **0xb1231a4a2dd02f2276fa3c5e2a2f3436e6bfed23**: $2,040,922.43 total PnL
2. **0x083384f897ee0f19899168e3b1bec365f52a9012**: $1,600,229.82 total PnL
3. **0xbaaaf6571ab7d571043ff1e313a9609a10637864**: $940,157.21 total PnL

### Most Traded Assets
1. **HYPE**: 62,446 trades
2. **@107**: 27,385 trades
3. **BTC**: 20,135 trades
4. **ETH**: 10,862 trades
5. **SOL**: 8,523 trades

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download Datasets
```bash
python download_datasets.py
```

### 3. Run Basic Analysis
```bash
python sentiment_trader_analysis.py
```

### 4. Run Advanced Analysis
```bash
python advanced_analysis.py
```

### 5. View Results
- Check `sentiment_trader_analysis.html` for interactive dashboard
- Read `comprehensive_report.md` for detailed findings
- Review `analysis_summary.md` for key insights

## Analysis Scripts

### `sentiment_trader_analysis.py`
Main analysis script that:
- Loads and preprocesses datasets
- Analyzes trader performance by sentiment
- Creates interactive visualizations
- Generates key insights

### `advanced_analysis.py`
Advanced analysis that provides:
- Time-based pattern analysis
- Coin-sentiment correlations
- Risk-adjusted returns (Sharpe ratios)
- Trader sentiment preferences
- Trading strategy recommendations

### `explore_data.py`
Data exploration script that:
- Examines dataset structure
- Shows column names and data types
- Identifies unique values and patterns

## Key Insights

### 1. Sentiment-Based Strategy
- **Greed periods**: Highest returns but high volatility
- **Fear periods**: Steady volume with moderate returns
- **Neutral periods**: Avoid due to low returns
- **Extreme Greed**: Good risk-adjusted returns but require caution

### 2. Risk Management
- **Greed**: Reduce position sizes by 30% due to high volatility
- **Fear**: Standard position sizes, focus on volume
- **Extreme Greed**: Reduce position sizes by 50%, tight stops
- **Neutral**: Increase position sizes by 20% due to low volatility

### 3. Asset Selection
- **Greed**: Focus on ZRO, @85, ME, EIGEN
- **Fear**: Focus on DOGE, ENA, AVAX, @109, ETH, SOL
- **Extreme Greed**: Limited opportunities, focus on SUI
- **Neutral**: Focus on established assets

## Interactive Dashboard

The `sentiment_trader_analysis.html` file contains an interactive dashboard with:
- Trader performance by sentiment
- Trading volume analysis
- PnL distribution patterns
- Top trader rankings
- Daily trading activity
- Sentiment timeline visualization

## Strategic Recommendations

### For Traders:
1. **Timing**: Increase activity during Greed sentiment periods
2. **Risk Management**: Implement tighter stops during Greed periods
3. **Asset Selection**: Focus on high-volume assets like HYPE and @107
4. **Position Sizing**: Adjust based on sentiment volatility

### For Portfolio Managers:
1. **Sentiment Monitoring**: Use Fear/Greed Index as market timing tool
2. **Diversification**: Spread risk across different sentiment periods
3. **Performance Tracking**: Monitor returns by sentiment category

### For Risk Management:
1. **Volatility Adjustment**: Increase margin requirements during Greed periods
2. **Position Limits**: Implement stricter limits during high-volatility periods
3. **Enhanced Monitoring**: During sentiment transitions

## Data Sources

- **Historical Trader Data**: Hyperliquid trading data with account, coin, execution price, size, side, timestamp, PnL, etc.
- **Fear/Greed Index**: Bitcoin market sentiment data with timestamp, value, classification, and date

## Technical Details

- **Data Processing**: Pandas for manipulation and merging
- **Visualization**: Plotly for interactive dashboards
- **Statistical Analysis**: Comprehensive performance metrics
- **Risk Assessment**: Sharpe ratios and volatility analysis
- **Coverage**: March 2023 to February 2025 (2+ years)
- **Sample Size**: 184,263 trades, 32 traders, 246 unique assets

## Files Description

| File | Description |
|------|-------------|
| `download_datasets.py` | Downloads datasets from Google Drive |
| `explore_data.py` | Explores dataset structure and content |
| `sentiment_trader_analysis.py` | Main analysis with visualizations |
| `advanced_analysis.py` | Advanced insights and correlations |
| `analysis_summary.md` | Summary of key findings |
| `comprehensive_report.md` | Detailed analysis report |
| `sentiment_trader_analysis.html` | Interactive dashboard |
| `requirements.txt` | Python dependencies |

## Next Steps

1. **Real-time Implementation**: Develop automated sentiment monitoring
2. **Backtesting**: Validate strategies on historical data
3. **Risk Framework**: Implement sentiment-specific risk controls
4. **Performance Tracking**: Monitor strategy effectiveness over time
5. **Continuous Optimization**: Refine strategies based on new data

## Contact

For questions or collaboration on this analysis, please refer to the comprehensive report and interactive dashboard for detailed findings and implementation guidance. 