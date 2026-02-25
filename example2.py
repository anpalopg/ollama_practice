import streamlit as st
import ollama

#segundo ejemplo de ollama chat con streamlit, ejecutando código python generado por ollama, con manejo de errores y posibilidad de corregir el prompt en caso de error

st.title("Ollama Chat")
prompt = st.text_input("Enter your message:")
button_clicked = st.button("Send")

if button_clicked and prompt:
    if prompt:
        response = ollama.generate(model="llama3.1", prompt=prompt)
        st.markdown(response["response"])
        st.write(response)
