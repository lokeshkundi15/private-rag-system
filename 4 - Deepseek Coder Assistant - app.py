import streamlit as st
import ollama
from datetime import datetime

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# System prompt for the AI
prompt1 = '''
You are an AI assistant that will follow the below instructions:

1- Always respond in English language.
2- If you don't know the answer, just say you don't know.
3- You are specifically going to answer for programming languages.
4- You will not answer outside of the context.
'''

# Function to interact with Deepseek R1 model
def chat_with_deepseek(prompt):
    try:
        response = ollama.chat(
            model="deepseek-coder:latest",
            messages=[
                {"role": "system", "content": prompt1},
                {"role": "user", "content": prompt},
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error: Could not connect to the model. Please ensure the Deepseek R1 model is available. ({str(e)})"

# Streamlit app configuration
st.set_page_config(page_title="Deepseek R1 Coding Assistant", layout="wide")

# Custom CSS for a vibrant, eye-catching UI with visible input
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #1e3a8a, #7c3aed);
        padding: 30px;
        border-radius: 15px;
        min-height: 100vh;
    }
    .chat-container {
        max-height: 600px;
        overflow-y: auto;
        padding: 20px;
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
        margin-bottom: 20px;
    }
    .user-message {
        background: linear-gradient(90deg, #3b82f6, #60a5fa);
        color: white;
        padding: 12px 18px;
        border-radius: 15px 15px 5px 15px;
        margin: 10px 0;
        max-width: 75%;
        align-self: flex-end;
        text-align: left;
        animation: slideIn 0.3s ease;
    }
    .bot-message {
        background: linear-gradient(90deg, #10b981, #34d399);
        color: white;
        padding: 12px 18px;
        border-radius: 15px 15px 15px 5px;
        margin: 10px 0;
        max-width: 75%;
        animation: slideIn 0.3s ease;
    }
    .timestamp {
        font-size: 0.8em;
        color: #6b7280;
        margin-top: 5px;
    }
    .stTextInput > div > div > input {
        border-radius: 25px;
        padding: 12px 20px;
        border: 2px solid #1e3a8a;
        background-color: #ffffff;
        font-size: 1em;
        color: #1e3a8a;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    .stTextInput > div > div > input:focus {
        border-color: #7c3aed;
        outline: none;
        box-shadow: 0 0 8px rgba(124, 58, 237, 0.5);
    }
    .stTextInput > div > div > input::placeholder {
        color: #6b7280;
        opacity: 1;
    }
    .stForm {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    .stButton > button {
        background: linear-gradient(90deg, #7c3aed, #db2777);
        color: white;
        border-radius: 25px;
        padding: 12px 30px;
        border: none;
        font-weight: bold;
        transition: transform 0.2s;
    }
    .stButton > button:hover {
        transform: scale(1.05);
        background: linear-gradient(90deg, #5b21b6, #be185d);
    }
    .clear-button {
        background: linear-gradient(90deg, #ef4444, #f87171);
        color: white;
        border-radius: 25px;
        padding: 12px 30px;
        border: none;
        font-weight: bold;
        transition: transform 0.2s;
    }
    .clear-button:hover {
        transform: scale(1.05);
        background: linear-gradient(90deg, #b91c1c, #dc2626);
    }
    h1 {
        color: white;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        font-family: 'Arial', sans-serif;
    }
    .stMarkdown p {
        color: white;
        font-family: 'Arial', sans-serif;
    }
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>
""", unsafe_allow_html=True)

# App title and description
st.title("Deepseek R1 Coding Assistant")
st.markdown("Your vibrant coding companion! Ask about programming languages and frameworks, and get clear, concise answers.")

# Chat container for displaying messages
with st.container():
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for message in st.session_state.messages:
        timestamp = message["timestamp"].strftime("%H:%M %p")
        if message["role"] == "user":
            st.markdown(f'<div class="user-message">{message["content"]}<div class="timestamp">{timestamp}</div></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-message">{message["content"]}<div class="timestamp">{timestamp}</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Input form for user prompt
with st.form(key="user_input_form", clear_on_submit=True):
    user_prompt = st.text_input("Ask a coding question:", placeholder="e.g., How do I use async/await in Python?")
    submit_button = st.form_submit_button(label="Send")

# Handle form submission
if submit_button and user_prompt:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_prompt, "timestamp": datetime.now()})
    
    # Get response from Deepseek model
    response = chat_with_deepseek(user_prompt)
    
    # Add bot response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response, "timestamp": datetime.now()})
    
    # Refresh the page to display new messages
    st.rerun()

# Clear chat history button
if st.button("Clear Chat History", key="clear_button", help="Reset the conversation"):
    st.session_state.messages = []
    st.rerun()