import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Twitter Sentiment Analyzer")

# Fire a quick ping the moment the page loads — this starts waking the
# backend up in the background while the user is still typing their tweet,
# so by the time they click the button, it's often already awake.
if "backend_pinged" not in st.session_state:
    try:
        requests.get(f"{BACKEND_URL}/health", timeout=5)
    except requests.exceptions.RequestException:
        pass  # it's asleep — that's fine, this was just a wake-up nudge
    st.session_state["backend_pinged"] = True

tweet_text = st.text_area(
    "Enter a tweet",
    placeholder="e.g. This new update is amazing! #loveit",
    height=100,
)

if st.button("Analyze sentiment"):
    if not tweet_text.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Analyzing... (can take up to a minute if the server was asleep)"):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/predict",
                    json={"text": tweet_text},
                    timeout=90,  # was 30 — too short for a cold start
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
                st.error("Can't reach the backend. Is it deployed and running?")
            except requests.exceptions.Timeout:
                st.error("Taking unusually long — try clicking Analyze again, the server should be awake now.")
            except requests.exceptions.RequestException as e:
                st.error(f"Request failed: {e}")