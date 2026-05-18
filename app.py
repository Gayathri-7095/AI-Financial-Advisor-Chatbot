import streamlit as st

from services.gemini_service import generate_response

st.set_page_config(
    page_title="Financial Advisor Chatbot",
    page_icon="💰"
)

st.title("💰 Financial Advisor Chatbot")

st.write("AI-powered chatbot using Gemini API")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask your financial question...")

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Generating response..."):

            response = generate_response(user_input)

            st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )