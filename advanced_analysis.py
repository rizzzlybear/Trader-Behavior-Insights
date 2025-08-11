import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class AdvancedSentimentAnalyzer:
    def __init__(self):
        self.merged_data = None
        
    def load_merged_data(self):
        """Load the already processed merged data"""
        # Load historical data
        historical_data = pd.read_csv('data/historical_trader_data.csv')
        fear_greed_data = pd.read_csv('data/fear_greed_index.csv')
        
        # Process timestamps
        historical_data['Timestamp'] = pd.to_datetime(historical_data['Timestamp'], unit='ms')
        historical_data['date'] = historical_data['Timestamp'].dt.date
        fear_greed_data['date'] = pd.to_datetime(fear_greed_data['date']).dt.date
        
        # Merge datasets
        self.merged_data = pd.merge(
            historical_data,
            fear_greed_data,
            on='date',
            how='inner'
        )
        
        print(f"Loaded merged data: {self.merged_data.shape}")
        
    def analyze_sentiment_transitions(self):
        """Analyze how traders perform during sentiment transitions"""
        print("\n=== SENTIMENT TRANSITION ANALYSIS ===")
        
        # Create sentiment transition matrix
        sentiment_transitions = self.merged_data.groupby(['Account', 'classification']).size().unstack(fill_value=0)
        
        print("Sentiment Transition Patterns by Trader:")
        print(sentiment_transitions.head(10))
        
        # Calculate transition probabilities
        total_trades_by_sentiment = self.merged_data['classification'].value_counts()
        transition_probabilities = sentiment_transitions.div(total_trades_by_sentiment, axis=1)
        
        print("\nTransition Probabilities (Top 5 Traders):")
        print(transition_probabilities.head())
        
    def analyze_time_based_patterns(self):
        """Analyze patterns based on time of day and day of week"""
        print("\n=== TIME-BASED PATTERN ANALYSIS ===")
        
        # Add time-based features
        self.merged_data['hour'] = self.merged_data['Timestamp'].dt.hour
        self.merged_data['day_of_week'] = self.merged_data['Timestamp'].dt.day_name()
        self.merged_data['month'] = self.merged_data['Timestamp'].dt.month
        
        # Performance by hour
        hourly_performance = self.merged_data.groupby('hour')['Closed PnL'].agg(['mean', 'count', 'sum'])
        print("\nPerformance by Hour of Day:")
        print(hourly_performance.sort_values('mean', ascending=False).head(10))
        
        # Performance by day of week
        daily_performance = self.merged_data.groupby('day_of_week')['Closed PnL'].agg(['mean', 'count', 'sum'])
        print("\nPerformance by Day of Week:")
        print(daily_performance.sort_values('mean', ascending=False))
        
        # Sentiment by time
        sentiment_by_hour = self.merged_data.groupby(['hour', 'classification']).size().unstack(fill_value=0)
        print("\nSentiment Distribution by Hour:")
        print(sentiment_by_hour.head())
        
    def analyze_coin_sentiment_correlation(self):
        """Analyze correlation between specific coins and sentiment"""
        print("\n=== COIN-SENTIMENT CORRELATION ANALYSIS ===")
        
        # Top coins by volume
        top_coins = self.merged_data['Coin'].value_counts().head(10).index
        
        coin_sentiment_analysis = {}
        
        for coin in top_coins:
            coin_data = self.merged_data[self.merged_data['Coin'] == coin]
            
            if len(coin_data) > 100:  # Only analyze coins with sufficient data
                sentiment_performance = coin_data.groupby('classification')['Closed PnL'].agg(['mean', 'count', 'sum'])
                coin_sentiment_analysis[coin] = sentiment_performance
        
        print("Performance by Coin and Sentiment (Top 10 Coins):")
        for coin, data in coin_sentiment_analysis.items():
            print(f"\n{coin}:")
            print(data)
            
    def analyze_risk_adjusted_returns(self):
        """Calculate risk-adjusted returns by sentiment"""
        print("\n=== RISK-ADJUSTED RETURNS ANALYSIS ===")
        
        # Calculate Sharpe ratio for each sentiment
        sentiment_metrics = {}
        
        for sentiment in self.merged_data['classification'].unique():
            sentiment_data = self.merged_data[self.merged_data['classification'] == sentiment]['Closed PnL']
            
            if len(sentiment_data) > 0:
                mean_return = sentiment_data.mean()
                std_return = sentiment_data.std()
                sharpe_ratio = mean_return / std_return if std_return > 0 else 0
                
                sentiment_metrics[sentiment] = {
                    'Mean_Return': mean_return,
                    'Std_Return': std_return,
                    'Sharpe_Ratio': sharpe_ratio,
                    'Trade_Count': len(sentiment_data),
                    'Total_Return': sentiment_data.sum()
                }
        
        risk_metrics_df = pd.DataFrame(sentiment_metrics).T
        print("Risk-Adjusted Returns by Sentiment:")
        print(risk_metrics_df.sort_values('Sharpe_Ratio', ascending=False))
        
    def analyze_trader_sentiment_preference(self):
        """Analyze which traders prefer which sentiments"""
        print("\n=== TRADER SENTIMENT PREFERENCE ANALYSIS ===")
        
        # Calculate sentiment preference for each trader
        trader_sentiment_pref = self.merged_data.groupby(['Account', 'classification']).agg({
            'Closed PnL': ['sum', 'mean', 'count']
        }).round(2)
        
        # Flatten column names
        trader_sentiment_pref.columns = ['_'.join(col).strip() for col in trader_sentiment_pref.columns]
        
        print("Top 10 Traders by Sentiment Preference:")
        print(trader_sentiment_pref.head(10))
        
        # Find traders who perform best in each sentiment
        for sentiment in self.merged_data['classification'].unique():
            sentiment_traders = self.merged_data[self.merged_data['classification'] == sentiment]
            if len(sentiment_traders) > 0:
                best_trader = sentiment_traders.groupby('Account')['Closed PnL'].sum().idxmax()
                best_pnl = sentiment_traders.groupby('Account')['Closed PnL'].sum().max()
                print(f"\nBest trader during {sentiment}: {best_trader[:10]}... (PnL: ${best_pnl:.2f})")
                
    def generate_trading_strategy_recommendations(self):
        """Generate specific trading strategy recommendations"""
        print("\n=== TRADING STRATEGY RECOMMENDATIONS ===")
        
        recommendations = []
        
        # Analyze best performing combinations
        coin_sentiment_performance = self.merged_data.groupby(['Coin', 'classification'])['Closed PnL'].agg(['mean', 'count']).reset_index()
        coin_sentiment_performance = coin_sentiment_performance[coin_sentiment_performance['count'] >= 10]  # Minimum 10 trades
        
        best_combinations = coin_sentiment_performance.nlargest(10, 'mean')
        
        print("Top 10 Coin-Sentiment Combinations:")
        print(best_combinations)
        
        # Time-based recommendations
        hourly_sentiment = self.merged_data.groupby(['hour', 'classification'])['Closed PnL'].mean().unstack(fill_value=0)
        best_hour_sentiment = hourly_sentiment.idxmax(axis=1)
        
        print("\nBest Sentiment by Hour:")
        for hour, sentiment in best_hour_sentiment.items():
            if sentiment != 0:
                print(f"Hour {hour}: {sentiment}")
                
        # Risk management recommendations
        sentiment_volatility = self.merged_data.groupby('classification')['Closed PnL'].std()
        print(f"\nVolatility by Sentiment:")
        print(sentiment_volatility.sort_values(ascending=False))
        
        return recommendations
        
    def run_advanced_analysis(self):
        """Run all advanced analyses"""
        print("=== ADVANCED SENTIMENT-TRADER ANALYSIS ===")
        
        self.load_merged_data()
        self.analyze_sentiment_transitions()
        self.analyze_time_based_patterns()
        self.analyze_coin_sentiment_correlation()
        self.analyze_risk_adjusted_returns()
        self.analyze_trader_sentiment_preference()
        self.generate_trading_strategy_recommendations()
        
        print("\n=== ADVANCED ANALYSIS COMPLETE ===")

if __name__ == "__main__":
    analyzer = AdvancedSentimentAnalyzer()
    analyzer.run_advanced_analysis() 