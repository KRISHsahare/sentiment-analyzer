import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Twitter Sentiment Analyzer")

tweet_text = st.text_area(
    "Enter a tweet",
    placeholder="e.g. This new update is amazing! #loveit",
    height=100,
)

if st.button("Analyze sentiment"):
    if not tweet_text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            response = requests.post(
                f"{BACKEND_URL}/predict",
                json={"text": tweet_text},
                timeout=30,
            )
            response.raise_for_status()
            result = response.json()

            st.subheader(f"Predicted sentiment: {result['sentiment']}")
            if result["confidence"] is not None:
                st.progress(result["confidence"])
                st.caption(f"Confidence: {result['confidence']:.1%}")
            else:
                st.caption("Confidence score not available for this model.")

        except requests.exceptions.ConnectionError:
            st.error("Can't reach the backend. Is it running on port 8000?")
        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")