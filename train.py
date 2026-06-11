import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib

df = pd.read_csv(
    "data/all-data.csv",
    encoding="latin1",
    header=None
)

df.columns = ["sentiment", "headline"]

print("Dataset Size:", len(df))

X = df["headline"]
y = df["sentiment"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(max_iter=2000))
])

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print(f"\nAccuracy: {accuracy:.4f}\n")

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

joblib.dump(model, "forex_sentiment.pkl")

print("Model Saved Successfully!")