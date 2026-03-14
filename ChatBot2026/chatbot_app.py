import streamlit as st
import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords')

# تحميل الداتا
df = pd.read_csv("medquad.csv")

df = df[['question','answer']]
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# تنظيف النص
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

df["clean_question"] = df["question"].apply(clean_text)

# TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["clean_question"])

# دالة الشات بوت
def chatbot_response(user_question):

    user_question = clean_text(user_question)

    q_vec = vectorizer.transform([user_question])

    similarity = cosine_similarity(q_vec, X)

    index = similarity.argmax()

    answer = df.iloc[index]["answer"]

    return answer

# واجهة Streamlit

st.title("🩺 Medical Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# إدخال المستخدم
user_input = st.chat_input("اكتب سؤالك الطبي هنا")

if user_input:

    st.session_state.messages.append({"role":"user","content":user_input})

    answer = chatbot_response(user_input)

    st.session_state.messages.append({"role":"assistant","content":answer})

    st.rerun()