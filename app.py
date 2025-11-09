import asyncio
import streamlit as st
from agents import Runner
from my_agents.health_agent import agent
from dotenv import load_dotenv
from agents import SQLiteSession

load_dotenv()

# Configure page
st.set_page_config(page_title="AI Health Assistant", page_icon="🩺", layout="centered")

st.title("🩺 AI Health Assistant")
st.caption("Describe your symptoms and get helpful AI-powered suggestions (with memory).")

# Initialize SQLite session 
session = SQLiteSession("user_1", "conversations.db")

# Initialize chat messages in UI session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🩺" if msg["role"] == "assistant" else "🙂"):
        st.markdown(msg["content"])

# Input prompt
if prompt := st.chat_input("Describe your symptoms..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🙂"):
        st.markdown(prompt)

    # Run the agent with SQLite session
    with st.chat_message("assistant", avatar="🩺"):
        with st.spinner("Thinking..."):
            result = asyncio.run(Runner.run(agent, prompt, session=session))
                        

            # Display final answer
            st.markdown(result.final_output)

    # Add to message history
    st.session_state.messages.append({"role": "assistant", "content": result.final_output})
