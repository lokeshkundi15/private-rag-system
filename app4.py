import streamlit as st
import ollama

# Streamlit యాప్ కాన్ఫిగరేషన్ (Professional Look)
st.set_page_config(
    page_title="Gemma 3:4b Coding Assistant", 
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Gemma 3:4b Coding Assistant")
st.markdown("---")
st.markdown("Google's Gemma 3 పవర్డ్‌ ప్రొఫెషనల్ కోడింగ్ హెల్పర్! ప్రోగ్రామింగ్ కి సంబంధించిన ఎలాంటి ప్రశ్నలైనా అడగండి.")

# ఇంటర్వ్యూవర్లను ఇంప్రెస్ చేసేలా స్ట్రిక్ట్ సిస్టమ్ ప్రాంప్ట్
SYSTEM_PROMPT = '''
You are an expert AI Coding Assistant powered by Google's Gemma 3 (4B) model.
Your instructions are:
1- Always respond in clear, professional English.
2- Provide code snippets with explanations whenever applicable.
3- If you don't know the answer or if the question is outside of programming/IT context, politely state that you can only assist with coding and technical questions.
'''

# చాట్ హిస్టరీ సెషన్ స్టేట్
if "messages" not in st.session_state:
    st.session_state.messages = []

# Gemma 3 మోడల్‌తో మాట్లాడే ప్రొఫెషనల్ ఫంక్షన్
def chat_with_gemma(user_query):
    try:
        response = ollama.chat(
            model="gemma3:4b",  # 👈 మీ సిస్టమ్‌లోని మోడల్ పేరు
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query},
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"❌ Error: Could not connect to Ollama. Ensure 'gemma3:4b' is running. ({str(e)})"

# పాత చాట్ మెసేజ్‌లను స్క్రీన్ పై చూపించడం
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# యూజర్ ఇన్‌పుట్ (Modern Chat Input)
if user_prompt := st.chat_input("Ask a coding question (e.g., Explain QuickSort in Python)..."):
    
    # యూజర్ మెసేజ్ చూపించడం
    with st.chat_message("user"):
        st.markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    
    # Gemma 3 రెస్పాన్స్ జనరేషన్
    with st.chat_message("assistant"):
        with st.spinner("Gemma 3 is analyzing and writing code..."):
            response = chat_with_gemma(user_prompt)
            st.markdown(response)
            
    # హిస్టరీ సేవ్
    st.session_state.messages.append({"role": "assistant", "content": response})

# సైడ్‌బార్ ఆప్షన్స్
st.sidebar.title("🎛️ Control Panel")
st.sidebar.info("Model: Google Gemma 3 (4B)\nEnvironment: Ollama Local Server")
if st.sidebar.button("🗑️ Clear Chat History", use_container_width=True):
    st.session_state.messages = []
    st.rerun()