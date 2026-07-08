import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Page setup
st.set_page_config(page_title="ChatBuddy", page_icon="🤖")
st.title("🤖 ChatBuddy")
st.caption("A friendly streaming chatbot built with LangChain and Streamlit")

# Initialize the chat model
llm = ChatOpenAI(
    model="gpt-4o-mini",       # you can change this to any model you have access to
    temperature=0.7,
    streaming=True,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Initialize chat history in session_state (so it persists across reruns)
if "messages" not in st.session_state:
    st.session_state.messages = [
        AIMessage(content="Hi! I'm ChatBuddy. How can I help you today?")
    ]

# Display previous messages
for msg in st.session_state.messages:
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

# Chat input box
user_input = st.chat_input("Type your message here...")

if user_input:
    # Show user's message
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    # Stream the AI's response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""

        for chunk in llm.stream(st.session_state.messages):
            full_response += chunk.content
            response_placeholder.markdown(full_response + "▌")

        response_placeholder.markdown(full_response)

    # Save AI response to history
    st.session_state.messages.append(AIMessage(content=full_response))