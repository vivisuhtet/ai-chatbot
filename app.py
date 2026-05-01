import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Assistant Chatbot")
st.markdown("Powered by Gemini AI — ask me anything!")

genai.configure(api_key="AIzaSyCVkJWE3BLs1fSBVx92IIkcP-4WdkTjVzA")
model = genai.GenerativeModel("gemini-1.5-flash")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        response = st.session_state.chat.send_message(prompt)
        reply = response.text
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
