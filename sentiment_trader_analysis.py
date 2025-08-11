import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class SentimentTraderAnalyzer:
    def __init__(self):
        self.historical_data = None
        self.fear_greed_data = None
        self.merged_data = None
        
    def load_data(self):
        """Load and preprocess the datasets"""
        print("Loading datasets...")
        
        # Load Historical Trader Data
        self.historical_data = pd.read_csv('data/historical_trader_data.csv')
        print(f"Historical data shape: {self.historical_data.shape}")
        print(f"Historical data columns: {list(self.historical_data.columns)}")
        
        # Load Fear Greed Index Data
        self.fear_greed_data = pd.read_csv('data/fear_greed_index.csv')
        print(f"Fear Greed data shape: {self.fear_greed_data.shape}")
        print(f"Fear Greed data columns: {list(self.fear_greed_data.columns)}")
        
        # Display sample data
        print("\nSample Historical Data:")
        print(self.historical_data.head())
        print("\nSample Fear Greed Data:")
        print(self.fear_greed_data.head())
        
    def preprocess_data(self):
        """Preprocess and merge the datasets"""
        print("\nPreprocessing data...")
        
        # Convert timestamp columns to datetime
        if 'Timestamp' in self.historical_data.columns:
            # Historical data timestamps are in milliseconds
            self.historical_data['Timestamp'] = pd.to_datetime(self.historical_data['Timestamp'], unit='ms')
            self.historical_data['date'] = self.historical_data['Timestamp'].dt.date
        
        if 'date' in self.fear_greed_data.columns:
            self.fear_greed_data['date'] = pd.to_datetime(self.fear_greed_data['date']).dt.date
        
        # Merge datasets on date
        self.merged_data = pd.merge(
            self.historical_data,
            self.fear_greed_data,
            on='date',
            how='inner'
        )
        
        print(f"Merged data shape: {self.merged_data.shape}")
        print(f"Date range: {self.merged_data['date'].min()} to {self.merged_data['date'].max()}")
        
    def analyze_trader_performance(self):
        """Analyze trader performance metrics"""
        print("\n=== TRADER PERFORMANCE ANALYSIS ===")
        
        # Calculate performance metrics by trader
        if 'Account' in self.merged_data.columns and 'Closed PnL' in self.merged_data.columns:
            trader_performance = self.merged_data.groupby('Account').agg({
                'Closed PnL': ['sum', 'mean', 'count'],
                'classification': lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else 'Unknown'
            }).round(2)
            
            trader_performance.columns = ['Total_PnL', 'Avg_PnL', 'Trade_Count', 'Most_Common_Sentiment']
            print("\nTop 10 Traders by Total PnL:")
            print(trader_performance.nlargest(10, 'Total_PnL'))
            
            # Performance by sentiment
            sentiment_performance = self.merged_data.groupby('classification').agg({
                'Closed PnL': ['sum', 'mean', 'count']
            }).round(2)
            
            sentiment_performance.columns = ['Total_PnL', 'Avg_PnL', 'Trade_Count']
            print("\nPerformance by Market Sentiment:")
            print(sentiment_performance)
            
    def analyze_sentiment_patterns(self):
        """Analyze patterns in market sentiment and trading behavior"""
        print("\n=== SENTIMENT PATTERN ANALYSIS ===")
        
        # Sentiment distribution
        sentiment_counts = self.merged_data['classification'].value_counts()
        print(f"\nSentiment Distribution:\n{sentiment_counts}")
        
        # Trading volume by sentiment
        if 'Size USD' in self.merged_data.columns:
            volume_by_sentiment = self.merged_data.groupby('classification')['Size USD'].agg(['sum', 'mean', 'count'])
            volume_by_sentiment.columns = ['Total_Volume_USD', 'Avg_Size_USD', 'Trade_Count']
            print(f"\nTrading Volume by Sentiment:\n{volume_by_sentiment}")
        
        # Coin trading patterns by sentiment
        if 'Coin' in self.merged_data.columns:
            coin_by_sentiment = self.merged_data.groupby(['classification', 'Coin']).size().unstack(fill_value=0)
            print(f"\nTop 10 Coins by Trading Activity:")
            coin_totals = coin_by_sentiment.sum().sort_values(ascending=False)
            print(coin_totals.head(10))
        
    def create_visualizations(self):
        """Create comprehensive visualizations"""
        print("\n=== CREATING VISUALIZATIONS ===")
        
        # Create a comprehensive dashboard
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=(
                'Trader Performance by Sentiment',
                'Trading Volume by Sentiment',
                'PnL Distribution by Sentiment',
                'Top Traders by PnL',
                'Daily Trading Activity',
                'Sentiment Timeline'
            ),
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "histogram"}, {"type": "bar"}],
                   [{"type": "scatter"}, {"type": "scatter"}]]
        )
        
        # 1. Trader Performance by Sentiment
        if 'classification' in self.merged_data.columns and 'Closed PnL' in self.merged_data.columns:
            performance_by_sentiment = self.merged_data.groupby('classification')['Closed PnL'].mean()
            fig.add_trace(
                go.Bar(x=performance_by_sentiment.index, y=performance_by_sentiment.values, name='Avg PnL'),
                row=1, col=1
            )
        
        # 2. Trading Volume by Sentiment
        if 'Size USD' in self.merged_data.columns:
            volume_by_sentiment = self.merged_data.groupby('classification')['Size USD'].sum()
            fig.add_trace(
                go.Bar(x=volume_by_sentiment.index, y=volume_by_sentiment.values, name='Total Volume USD'),
                row=1, col=2
            )
        
        # 3. PnL Distribution by Sentiment
        if 'Closed PnL' in self.merged_data.columns:
            for sentiment in self.merged_data['classification'].unique():
                sentiment_data = self.merged_data[self.merged_data['classification'] == sentiment]['Closed PnL']
                fig.add_trace(
                    go.Histogram(x=sentiment_data, name=sentiment, opacity=0.7),
                    row=2, col=1
                )
        
        # 4. Top Traders by PnL
        if 'Account' in self.merged_data.columns and 'Closed PnL' in self.merged_data.columns:
            top_traders = self.merged_data.groupby('Account')['Closed PnL'].sum().nlargest(10)
            fig.add_trace(
                go.Bar(x=top_traders.index, y=top_traders.values, name='Total PnL'),
                row=2, col=2
            )
        
        # 5. Daily Trading Activity
        if 'date' in self.merged_data.columns:
            daily_trades = self.merged_data.groupby('date').size()
            fig.add_trace(
                go.Scatter(x=daily_trades.index, y=daily_trades.values, mode='lines+markers', name='Daily Trades'),
                row=3, col=1
            )
        
        # 6. Sentiment Timeline
        if 'date' in self.merged_data.columns:
            sentiment_timeline = self.merged_data.groupby(['date', 'classification']).size().unstack(fill_value=0)
            for sentiment in sentiment_timeline.columns:
                fig.add_trace(
                    go.Scatter(x=sentiment_timeline.index, y=sentiment_timeline[sentiment], 
                              mode='lines', name=sentiment),
                    row=3, col=2
                )
        
        fig.update_layout(height=1200, title_text="Trader Performance vs Market Sentiment Analysis")
        fig.write_html("sentiment_trader_analysis.html")
        print("Interactive dashboard saved as 'sentiment_trader_analysis.html'")
        
    def generate_insights(self):
        """Generate actionable insights from the analysis"""
        print("\n=== KEY INSIGHTS ===")
        
        insights = []
        
        # Performance insights
        if 'Closed PnL' in self.merged_data.columns and 'classification' in self.merged_data.columns:
            sentiment_performance = self.merged_data.groupby('classification')['Closed PnL'].mean()
            best_sentiment = sentiment_performance.idxmax()
            worst_sentiment = sentiment_performance.idxmin()
            
            insights.append(f"Best performing sentiment: {best_sentiment} (Avg PnL: ${sentiment_performance[best_sentiment]:.2f})")
            insights.append(f"Worst performing sentiment: {worst_sentiment} (Avg PnL: ${sentiment_performance[worst_sentiment]:.2f})")
        
        # Volume insights
        if 'Size USD' in self.merged_data.columns:
            volume_by_sentiment = self.merged_data.groupby('classification')['Size USD'].sum()
            highest_volume_sentiment = volume_by_sentiment.idxmax()
            insights.append(f"Highest trading volume during: {highest_volume_sentiment} (${volume_by_sentiment[highest_volume_sentiment]:,.2f})")
        
        # Trader insights
        if 'Account' in self.merged_data.columns and 'Closed PnL' in self.merged_data.columns:
            trader_performance = self.merged_data.groupby('Account')['Closed PnL'].sum()
            best_trader = trader_performance.idxmax()
            insights.append(f"Best performing trader: {best_trader[:10]}... (Total PnL: ${trader_performance[best_trader]:.2f})")
        
        # Coin insights
        if 'Coin' in self.merged_data.columns:
            coin_counts = self.merged_data['Coin'].value_counts()
            most_traded_coin = coin_counts.index[0]
            insights.append(f"Most traded coin: {most_traded_coin} ({coin_counts[most_traded_coin]} trades)")
        
        # Risk analysis
        if 'Closed PnL' in self.merged_data.columns:
            pnl_std = self.merged_data.groupby('classification')['Closed PnL'].std()
            highest_risk = pnl_std.idxmax()
            insights.append(f"Highest PnL volatility during: {highest_risk} (Std Dev: ${pnl_std[highest_risk]:.2f})")
        
        for insight in insights:
            print(f"• {insight}")
        
        return insights
    
    def run_analysis(self):
        """Run the complete analysis pipeline"""
        print("=== SENTIMENT-TRADER PERFORMANCE ANALYSIS ===")
        
        self.load_data()
        self.preprocess_data()
        self.analyze_trader_performance()
        self.analyze_sentiment_patterns()
        self.create_visualizations()
        insights = self.generate_insights()
        
        print("\n=== ANALYSIS COMPLETE ===")
        print("Check 'sentiment_trader_analysis.html' for interactive visualizations")
        
        return insights

if __name__ == "__main__":
    analyzer = SentimentTraderAnalyzer()
    insights = analyzer.run_analysis() 