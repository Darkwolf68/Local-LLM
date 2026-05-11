import streamlit as st
import requests

st.title("💻 Coding Assistant")

user_input = st.text_area("Ask your coding question")

if st.button("Ask"):
    res = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": user_input}
    )
    
    data = res.json()
    
    # safer handling
    if "response" in data:
        st.write(data["response"])
    else:
        st.write(data)
