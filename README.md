# 📈 ForexPulse AI

## AI-Powered Financial News Intelligence System

ForexPulse AI is a Machine Learning and NLP-based financial news intelligence platform that analyzes financial headlines and predicts market sentiment. The system provides sentiment classification, confidence analysis, trading signals, currency detection, and market impact scoring through an interactive Streamlit dashboard.

---

## 🚀 Features

* Financial News Sentiment Analysis
* Positive, Negative, and Neutral Classification
* Trading Signal Generation (BUY / SELL / WAIT)
* Currency Detection (USD, EUR, GBP, JPY)
* Confidence Score Visualization
* Market Impact Score
* Interactive Streamlit Dashboard
* Real-Time User Input Analysis

---

## 🧠 Machine Learning Pipeline

### Dataset

* FinancialPhraseBank Dataset
* 4,846 Financial News Headlines
* Real-world financial sentiment data

### Preprocessing

* Text Cleaning
* TF-IDF Vectorization

### Model

* Logistic Regression

### Performance

| Metric       | Value                       |
| ------------ | --------------------------- |
| Dataset Size | 4,846 Headlines             |
| Accuracy     | 76.8%                       |
| Classes      | Positive, Negative, Neutral |

Classification Report:

| Class    | Precision | Recall | F1-Score |
| -------- | --------- | ------ | -------- |
| Negative | 0.90      | 0.48   | 0.63     |
| Neutral  | 0.75      | 0.95   | 0.84     |
| Positive | 0.80      | 0.52   | 0.63     |

---

## 🖥️ Dashboard Features

### Sentiment Prediction

Predicts whether a financial headline is:

* Positive
* Negative
* Neutral

### Trading Signal

| Sentiment | Signal |
| --------- | ------ |
| Positive  | BUY    |
| Negative  | SELL   |
| Neutral   | WAIT   |

### Market Impact Score

Calculates a confidence-based market impact score ranging from:

0 → Low Impact

10 → High Impact

### Currency Detection

Supported currencies:

* USD
* EUR
* GBP
* JPY

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-Learn
* Streamlit
* Joblib
* NLP
* TF-IDF Vectorization
* Logistic Regression

---

## 📂 Project Structure

ForexPulse-AI/

├── data/

│ └── all-data.csv

├── screenshots/

│ ├── positive.png

│ ├── negative.png

│ └── neutral.png

├── app.py

├── train.py

├── forex_sentiment.pkl

├── requirements.txt

├── README.md

└── .gitignore

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ForexPulse-AI.git
cd ForexPulse-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train.py
```

Run the application:

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Positive Prediction

Displays positive market sentiment with BUY signal and confidence analysis.

### Negative Prediction

Displays negative market sentiment with SELL signal and confidence analysis.

### Neutral Prediction

Displays neutral market sentiment with WAIT signal and confidence analysis.

---

## 🔮 Future Improvements

* Real-Time Financial News APIs
* Forex Pair Recommendations
* News Aggregation System
* Transformer Models (FinBERT, BERT)
* Live Market Dashboard
* Risk Assessment Engine
* Portfolio Recommendation System

---

## 📌 Resume Highlight

Developed ForexPulse AI, an NLP-powered Financial News Intelligence System trained on 4,846 financial headlines using TF-IDF Vectorization and Logistic Regression, achieving 76.8% classification accuracy. Built an interactive Streamlit dashboard featuring sentiment prediction, confidence analysis, currency detection, trading signal generation, and market impact scoring.

---

## 👨‍💻 Author

Chandu

B.Tech Computer Science & Engineering (AI)

Interested in Machine Learning, Artificial Intelligence, and Financial Markets.
