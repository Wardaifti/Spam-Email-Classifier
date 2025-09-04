# Spam-Email-Classifier

This project is a Spam Detection System that predicts whether a given email or SMS message is Spam or Not Spam using Natural Language Processing (NLP) and Machine Learning techniques.
The system is implemented in Python and deployed as an interactive Streamlit web app.
##  ✅ Project Overview

Spam messages are a major concern in digital communication. This project uses the SMS Spam Collection Dataset and applies text preprocessing, feature extraction, and machine learning algorithms to classify messages as Spam or Ham (Not Spam).

## I followed these steps:

### Dataset Collection

Dataset: SMS Spam Collection Dataset

Two columns:

label → Spam / Ham

message → Text message content

### Data Preprocessing

Converted text to lowercase

Removed punctuation, numbers, and special characters

Removed stopwords

Tokenization and cleaning

Created a new clean column with processed text

### Exploratory Data Analysis (EDA)

Checked dataset shape, null values, and duplicates

Checked class imbalance (Ham ≈ 86.59%, Spam ≈ 13.41%)

### Visualized:

Class distribution bar chart

WordCloud for Spam and Ham messages

Top 20 frequent words in Spam vs Ham

### Handling Imbalanced Data

Applied SMOTE (Synthetic Minority Oversampling Technique) to balance Spam and Ham messages in training data

Feature Extraction

Used TF-IDF Vectorization to convert text into numerical feature vectors

Limited features to 5000 for optimization

### Model Training

Trained multiple ML models:

✅ Logistic Regression

✅ Naive Bayes

✅ Support Vector Machine (SVM)

✅ Random Forest

### Evaluated using:

Accuracy

Precision

Recall

F1-Score

### Model Comparison

Plotted bar chart for model performance comparison

Selected best model (Logistic Regression) based on F1-score and overall performance

### Visualization

Confusion Matrix for the best model

WordCloud for Spam vs Ham

### Saved:

Trained Model → spam_classifier.pkl

TF-IDF Vectorizer → tfidf_vectorizer.pkl

Built an interactive Streamlit Web App:

Input a message

Shows prediction (Spam or Not Spam)

Displays confidence score

Shows cleaned version of input

Added prediction history and dynamic UI updates

## ✅ Project Structure
📂 spam-detector
├── app.py                # Streamlit application
├── spam_classifier.pkl   # Trained model
├── tfidf_vectorizer.pkl  # TF-IDF vectorizer
├── requirements.txt      # Dependencies
└── README.md             # Project documentation

## ✅ Technologies Used

## Python Libraries:

pandas, numpy → Data manipulation

matplotlib, seaborn → Visualizations

nltk → Text preprocessing

scikit-learn → Machine Learning models

imbalanced-learn → SMOTE for balancing data

wordcloud → WordCloud visualization

streamlit → Web app deployment

joblib / pickle → Model saving

## ✅ How to Run Locally
1. Clone the Repository
git clone https://github.com/Wardaifti/Spam-Email-Classifier
cd spam-detector

2. Install Dependencies
pip install -r requirements.txt

3. Run Streamlit App
streamlit run app.py

## ✅ Example Predictions
Input Message	Prediction
"Congratulations! You have won $100 gift card."	Spam 🚨
"Are we still meeting for lunch tomorrow?"	Not Spam ✅

## ✅ Future Improvements

Add LSTM / Deep Learning model for better accuracy

Include email header analysis

Support multiple languages

Deploy on Heroku / Render / Streamlit Cloud

## ✅ Sample Input to Test
Congratulations! You have won a free vacation to Bahamas. Click here to claim your prize now.


Expected Output → Spam 🚨

Hey, are we still on for dinner tonight?


Expected Output → Not Spam ✅

# 📌 Author: Warda Iftikhar
Email: wardahiftikhar18@gmail.com
