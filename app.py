import streamlit as st
import anthropic

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Assistant Chatbot")
st.markdown("Powered by Claude AI — ask me anything!")

client = anthropic.Anthropic(api_key="PASTE_KEY_HERE")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1024,
            system="You are a helpful, friendly AI assistant.",
            messages=st.session_state.messages
        )
        reply = response.content[0].text
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
