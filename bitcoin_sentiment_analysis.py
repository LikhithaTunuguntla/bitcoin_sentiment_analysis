# bitcoin_sentiment_analysis.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load datasets
# -----------------------------
trader_data = pd.read_csv(r"C:\Users\likhi\Downloads\historical_data.csv")
sentiment_data = pd.read_csv(r"C:\Users\likhi\Downloads\fear_greed_index.csv")

print("Sentiment columns:", sentiment_data.columns)
print("Trader columns:", trader_data.columns)

# -----------------------------
# Step 2: Clean and preprocess
# -----------------------------
# Convert trader timestamp
trader_data['Timestamp'] = pd.to_datetime(trader_data['Timestamp'], errors='coerce')
trader_data = trader_data.sort_values('Timestamp')

# Convert sentiment timestamp
sentiment_data['timestamp'] = pd.to_datetime(sentiment_data['timestamp'], errors='coerce')
sentiment_data = sentiment_data.sort_values('timestamp')

# Rename classification -> sentiment
sentiment_data = sentiment_data.rename(columns={'classification': 'sentiment'})

# -----------------------------
# Step 3: Merge datasets (nearest sentiment for each trade)
# -----------------------------
merged = pd.merge_asof(
    trader_data,
    sentiment_data[['timestamp', 'sentiment']],
    left_on='Timestamp',
    right_on='timestamp',
    direction='backward'
)

# -----------------------------
# Step 4: Exploratory analysis
# -----------------------------
# Average PnL by sentiment
avg_pnl = merged.groupby('sentiment')['Closed PnL'].mean()
print("\nAverage PnL by sentiment:\n", avg_pnl)

# Win rate (percentage of profitable trades)
win_rate = merged.groupby('sentiment')['Closed PnL'].apply(lambda x: (x > 0).mean())
print("\nWin Rate by sentiment:\n", win_rate)

# Average trade size (USD) by sentiment
avg_size_usd = merged.groupby('sentiment')['Size USD'].mean()
print("\nAverage Trade Size (USD) by sentiment:\n", avg_size_usd)
# -----------------------------
# Step 4b: Summary Table
# -----------------------------
summary = pd.DataFrame({
    "Average PnL": merged.groupby("sentiment")["Closed PnL"].mean(),
    "Win Rate": merged.groupby("sentiment")["Closed PnL"].apply(lambda x: (x > 0).mean()),
    "Average Trade Size (USD)": merged.groupby("sentiment")["Size USD"].mean()
})

print("\nSummary Table:\n", summary)
# -----------------------------
# Step 5: Visualizations
# -----------------------------
sns.set(style="whitegrid")

# PnL distribution by sentiment
plt.figure(figsize=(8, 5))
sns.boxplot(x='sentiment', y='Closed PnL', data=merged)
plt.title("Trader PnL vs Market Sentiment")
plt.show()

# Trade size distribution by sentiment (USD)
plt.figure(figsize=(8, 5))
sns.boxplot(x='sentiment', y='Size USD', data=merged)
plt.title("Trade Size (USD) vs Market Sentiment")
plt.show()

