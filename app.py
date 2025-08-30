import streamlit as st
import pickle
import nltk
import string
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Download NLTK resources (run once, then they stay saved locally)
nltk.download('punkt')
nltk.download('stopwords')

ps = PorterStemmer()

# Text preprocessing function
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():  # keep only words/numbers
            y.append(i)

    text = y[:]
    y.clear()

    # Remove stopwords & punctuation
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    # Stemming
    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# Load vectorizer and model
tdidf_vectorizer = pickle.load(open("vectorizer1.pkl", "rb"))
model = pickle.load(open("model1.pkl", "rb"))

# Streamlit App
st.title("📩 Email/SMS Spam Classifier")

input_sms = st.text_area("Enter the message to be classified")

if st.button("Predict"):
    # 1. Preprocess
    transformed_sms = transform_text(input_sms)

    # 2. Vectorize
    vector_input = tdidf_vectorizer.transform([transformed_sms])

    # 3. Predict
    prediction = model.predict(vector_input)[0]

    # 4. Display
    if prediction == 1:
        st.error("🚨 Spam")
    else:
        st.success("✅ Not Spam")
