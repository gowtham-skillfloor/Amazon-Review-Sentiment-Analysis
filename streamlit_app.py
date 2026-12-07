import streamlit as st
import requests
# Page config
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="🛒",
    layout="centered"
)
st.title("🛒 Product Review Sentiment Analyzer")
st.write("Enter a product review and get instant sentiment prediction!")
# Input box
review = st.text_area("Enter your product review here:", height=150)
# Predict button
if st.button("Analyze Sentiment"):
    if review.strip() == "":
        st.warning("Please enter a review first!")
    else:
        with st.spinner("Analyzing..."):
            # Call your Flask backend
            response = requests.post(
                "https://amazon-review-sentiment-analysis-1-lzy9.onrender.com/predict", 
                json={"reviews": review}
            )
            if response.ok:
                result = response.json()
            else:
                st.error(f"API Error {response.status_code}")
                st.code(response.text[:1000])
                st.stop()
            # result = response.json()
        # Display result
        sentiment = result['prediction']  # 'positive' or 'negative'
        # confidence = result['confidence']
        if "positive" in sentiment or "negative" in sentiment:
            st.success(f"Sentiment : {sentiment}")
        else:
            st.error(f"Sentiment : {sentiment}")
        # st.metric(label="Confidence", value=confidence)
