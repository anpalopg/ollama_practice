import ollama
import streamlit as st


#primer ejemplo de ollama chat con streamlit, ejecutando código python generado por ollama

st.title("Ollama Chat")

prompt = st.text_input("Enter your message:")
response = None

if prompt:
    response = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    )

if response:
    st.write(response)
