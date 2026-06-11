import streamlit as st
import joblib

st.set_page_config(
    page_title="ForexPulse AI",
    page_icon="📈",
    layout="wide"
)

model = joblib.load("forex_sentiment.pkl")

def detect_currency(text):
    currencies = []
    text = text.upper()

    if "USD" in text or "DOLLAR" in text:
        currencies.append("USD")

    if "EUR" in text:
        currencies.append("EUR")

    if "GBP" in text or "POUND" in text:
        currencies.append("GBP")

    if "JPY" in text or "YEN" in text:
        currencies.append("JPY")

    if len(currencies) == 0:
        currencies.append("UNKNOWN")

    return ", ".join(currencies)


st.title("📈 ForexPulse AI")
st.subheader("AI-Powered Forex Market Intelligence System")

headline = st.text_input(
    "Enter Forex News Headline",
    placeholder="Example: USD gains after strong employment data"
)

if st.button("Analyze Market"):
    prediction = model.predict([headline])[0]
    probabilities = model.predict_proba([headline])[0]

    currency = detect_currency(headline)

    # ✅ Fix 1: updated labels
    if prediction == "positive":
        signal = "BUY"
    elif prediction == "negative":
        signal = "SELL"
    else:
        signal = "WAIT"

    impact_score = round(max(probabilities) * 10, 2)

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        # ✅ Fix 3: confidence shown as delta
        st.metric(
            "Sentiment",
            prediction.upper(),
            f"{max(probabilities)*100:.1f}% confidence"
        )

    with col2:
        st.metric("Currency", currency)

    with col3:
        st.metric("Signal", signal)

    with col4:
        st.metric("Impact Score", f"{impact_score}/10")

    st.subheader("Market Analysis")

    # ✅ Fix 2: updated labels
    if prediction == "positive":
        st.success("Positive market sentiment detected")
    elif prediction == "negative":
        st.error("Negative market sentiment detected")
    else:
        st.info("Neutral market sentiment detected")

    st.subheader("Confidence Analysis")

    for label, prob in zip(model.classes_, probabilities):
        st.write(f"{label.upper()} : {prob:.2%}")
        st.progress(float(prob))