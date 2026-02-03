# Bitcoin Sentiment Analysis

This project explores the relationship between **Bitcoin market sentiment** (Fear/Greed Index) and **trader performance** using historical data from Hyperliquid.  
The goal is to uncover patterns that can inform smarter trading strategies.

---

## 📂 Datasets
- **Historical Trader Data (Hyperliquid):**  
  [Download here](https://drive.google.com/file/d/1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs/view?usp=sharing)

- **Fear & Greed Index:**  
  [Download here](https://drive.google.com/file/d/1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf/view?usp=sharing)

---

## ⚙️ Features
- Loads and preprocesses both datasets (timestamps, column renaming).
- Aligns trades with sentiment using nearest timestamp (`merge_asof`).
- Calculates:
  - Average Profit/Loss (PnL) by sentiment
  - Win Rate by sentiment
  - Average Trade Size (USD) by sentiment
- Generates summary tables and visualizations:
  - Boxplot of PnL vs sentiment
  - Boxplot of Trade Size vs sentiment

---

## ▶️ How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/bitcoin-sentiment-analysis.git
   cd bitcoin-sentiment-analysis

2. Install dependencies
    ```bash
    pip install -r requirements.txt

3. Run the script:
python bitcoin_sentiment_analysis.py

  
