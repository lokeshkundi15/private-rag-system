import streamlit as st
import ollama
from datetime import datetime

# Streamlit యాప్ కాన్ఫిగరేషన్
st.set_page_config(page_title="LLaMA 3.2 Coding Assistant", layout="centered")

st.title("🤖 LLaMA 3.2 Coding Assistant")
st.markdown("Your smart coding companion! Ask about programming languages and frameworks.")

# AI కి ఇచ్చే నియమాలు (System Prompt)
SYSTEM_PROMPT = '''
You are an AI assistant that will follow the below instructions:
1- Always respond in English language.
2- If you don't know the answer, just say you don't know.
3- You are specifically going to answer for programming languages.
4- You will not answer outside of the context.
'''

# చాట్ హిస్టరీని స్టోర్ చేయడానికి సెషన్ స్టేట్ ఇనిషియలైజ్ చేయడం
if "messages" not in st.session_state:
    st.session_state.messages = []

# ఎల్ఎల్ఎమ్ మోడల్‌తో మాట్లాడే ఫంక్షన్ (llama3.2:1b కి అప్‌డేట్ చేయబడింది)
def chat_with_llama(user_query):
    try:
        response = ollama.chat(
            model="llama3.2:1b",  # మీ దగ్గర ఉన్న మోడల్ పేరు ఇక్కడ ఇచ్చాము
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query},
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"❌ Error: Could not connect to Ollama. Is llama3.2:1b running? ({str(e)})"

# పాత చాట్ మెసేజ్‌లను స్క్రీన్ మీద చూపించడం (Streamlit అఫీషియల్ చాట్ UI)
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# యూజర్ నుండి ఇన్‌పుట్ తీసుకోవడం (కొత్త st.chat_input ఫీచర్)
if user_prompt := st.chat_input("Ask a coding question (e.g., How to reverse a list in Python?)"):
    
    # 1. యూజర్ మెసేజ్‌ని స్క్రీన్ మీద చూపించి, హిస్టరీలో సేవ్ చేయడం
    with st.chat_message("user"):
        st.markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    
    # 2. AI నుండి రెస్పాన్స్ తెప్పించడం
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat_with_llama(user_prompt)
            st.markdown(response)
            
    # 3. AI మెసేజ్‌ని హిస్టరీలో సేవ్ చేయడం
    st.session_state.messages.append({"role": "assistant", "content": response})

# చాట్ హిస్టరీని డిలీట్ చేసే బటన్ (Sidebar లోకి మార్చబడింది)
st.sidebar.title("Options")
if st.sidebar.button("Clear Chat History", use_container_width=True):
    st.session_state.messages = []
    st.rerun()