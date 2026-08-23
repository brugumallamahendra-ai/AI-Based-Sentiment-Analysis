import streamlit as st
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

st.set_page_config(
    page_title="AI Sentiment Analysis",
    page_icon="😊"
)

st.title("🤖 AI-Based Sentiment Analysis")
st.write("Enter text below to analyze its sentiment.")

text = st.text_area(
    "Enter your text:",
    placeholder="Example: I really enjoyed this product!"
)

if st.button("Analyze Sentiment"):

    if text.strip():

        score = sia.polarity_scores(text)["compound"]

        if score >= 0.05:
            sentiment = "Positive 😊"
        elif score <= -0.05:
            sentiment = "Negative 😞"
        else:
            sentiment = "Neutral 😐"

        st.subheader("Sentiment Result")
        st.success(sentiment)

        st.write("Sentiment Score:", score)

    else:
        st.warning("Please enter some text.")