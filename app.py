import streamlit as st
import pickle
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

ps = PorterStemmer()


def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)
    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)


tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

st.set_page_config(page_title="Spam Classifier",
                   page_icon="📧", layout="centered")

st.markdown("""
    <style>
    @keyframes gradientShift {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    @keyframes float1 { 0%,100% {transform: translate(0,0);} 50% {transform: translate(30px,40px);} }
    @keyframes float2 { 0%,100% {transform: translate(0,0);} 50% {transform: translate(-40px,30px);} }
    @keyframes float3 { 0%,100% {transform: translate(0,0);} 50% {transform: translate(20px,-30px);} }
    @keyframes floatIcon { 0%,100% {transform: translateY(0) rotate(0deg);} 50% {transform: translateY(-20px) rotate(8deg);} }

    .stApp {
        background: linear-gradient(-45deg, #C8D9E6, #F5EFEB, #A9C6DB, #F5EFEB);
        background-size: 400% 400%;
        animation: gradientShift 18s ease infinite;
    }

    .blob1 { position: fixed; top: -80px; left: -80px; width: 320px; height: 320px; border-radius: 50%;
        background: #567C8D; opacity: 0.25; filter: blur(70px); animation: float1 10s ease-in-out infinite; z-index: 0; }
    .blob2 { position: fixed; bottom: -100px; right: -60px; width: 350px; height: 350px; border-radius: 50%;
        background: #2F4156; opacity: 0.20; filter: blur(80px); animation: float2 12s ease-in-out infinite; z-index: 0; }
    .blob3 { position: fixed; top: 40%; right: -80px; width: 220px; height: 220px; border-radius: 50%;
        background: #567C8D; opacity: 0.18; filter: blur(60px); animation: float3 9s ease-in-out infinite; z-index: 0; }

    .icon1 { position: fixed; top: 12%; left: 8%; font-size: 40px; opacity: 0.18; animation: floatIcon 6s ease-in-out infinite; z-index: 0; }
    .icon2 { position: fixed; top: 70%; left: 12%; font-size: 34px; opacity: 0.15; animation: floatIcon 7s ease-in-out infinite; z-index: 0; }
    .icon3 { position: fixed; top: 20%; right: 10%; font-size: 38px; opacity: 0.15; animation: floatIcon 8s ease-in-out infinite; z-index: 0; }
    .icon4 { position: fixed; top: 78%; right: 14%; font-size: 30px; opacity: 0.15; animation: floatIcon 5.5s ease-in-out infinite; z-index: 0; }

    .glass-card {
        position: relative; z-index: 1;
        background: rgba(255, 255, 255, 0.35);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(255, 255, 255, 0.5);
        border-radius: 24px;
        padding: 40px 35px;
        box-shadow: 0 8px 32px rgba(47, 65, 86, 0.25);
        margin-top: 20px;
    }

    h1 { color: #2F4156 !important; text-align: center; font-weight: 800; margin-bottom: 5px !important; }
    .subtitle { text-align: center; color: #567C8D; font-size: 16px; margin-bottom: 25px; font-weight: 500; }

    .stTextArea textarea {
        background-color: rgba(255,255,255,0.6) !important;
        color: #2F4156 !important;
        border: 1.5px solid #567C8D !important;
        border-radius: 14px !important;
        font-size: 15px !important;
    }

    div.stButton > button {
        background: linear-gradient(135deg, #567C8D, #2F4156);
        color: white; border: none; border-radius: 12px;
        padding: 10px 30px; font-size: 16px; font-weight: 600;
        width: 100%; transition: 0.3s;
        box-shadow: 0 4px 15px rgba(47,65,86,0.3);
    }
    div.stButton > button:hover { transform: scale(1.02); box-shadow: 0 6px 20px rgba(47,65,86,0.4); }

    .result-spam {
        background: rgba(200, 60, 60, 0.15); backdrop-filter: blur(10px);
        border: 1.5px solid rgba(200, 60, 60, 0.5); color: #8B2E2E;
        padding: 20px; border-radius: 16px; text-align: center;
        font-size: 24px; font-weight: 700; margin-top: 20px;
    }
    .result-safe {
        background: rgba(86, 124, 141, 0.15); backdrop-filter: blur(10px);
        border: 1.5px solid #567C8D; color: #2F4156;
        padding: 20px; border-radius: 16px; text-align: center;
        font-size: 24px; font-weight: 700; margin-top: 20px;
    }
    </style>

    <div class="blob1"></div>
    <div class="blob2"></div>
    <div class="blob3"></div>
    <div class="icon1">📧</div>
    <div class="icon2">🔒</div>
    <div class="icon3">🚫</div>
    <div class="icon4">✉️</div>
""", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)

st.title("📧 Email/SMS Spam Classifier")
st.markdown('<p class="subtitle">Paste any message below to check if it\'s Spam or Not Spam</p>',
            unsafe_allow_html=True)

input_sms = st.text_area(
    "", placeholder="Type or paste your message here...", height=150)

if st.button('🔍 Predict'):
    if input_sms.strip() == "":
        st.warning("⚠️ Please enter a message first.")
    else:
        transformed_sms = transform_text(input_sms)
        vector_input = tfidf.transform([transformed_sms])
        result = model.predict(vector_input)[0]

        if result == 1:
            st.markdown(
                '<div class="result-spam">🚨 This is SPAM</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<div class="result-safe">✅ This is NOT Spam</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
