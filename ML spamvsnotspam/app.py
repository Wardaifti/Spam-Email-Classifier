import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords if not available
nltk.download('stopwords')

# Load the model and vectorizer
model = joblib.load('spam_classifier.pkl')
tfidf = joblib.load('tfidf_vectorizer.pkl')

stop_words = set(stopwords.words('english'))

# Function to clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    words = [word for word in text.split() if word not in stop_words]
    return " ".join(words)

# Streamlit UI
st.title("📩 Spam Message Detector")
st.write("Check if a message is **Spam** or **Not Spam** using a Machine Learning model.")

# Input box
user_input = st.text_area("Enter a message:")

if st.button("Check"):
    if user_input.strip() != "":
        cleaned = clean_text(user_input)
        vec = tfidf.transform([cleaned])
        prediction = model.predict(vec)[0]
        if prediction == 1:
            st.error("🚨 This message is **SPAM**!")
        else:
            st.success("✅ This message is **NOT Spam**.")
    else:
        st.warning("Please enter a message before checking.")
