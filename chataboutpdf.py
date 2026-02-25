#lo mismo organicemos mejor en funciones y  pip install PyMuPDF
import streamlit as st
import ollama
import fitz
import os


def extract_text_from_pdf(uploaded_file):
    doc=fitz.open(uploaded_file)
    text= ""
    for page in doc:
        text += page.get_text()
    return text


def save_uploaded_file(uploaded_file):
    save_path =os.getcwd()
    file_path =os.path.join(save_path , uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write (uploaded_file.getbuffer())
    return st.success(f"Archivo '{uploaded_file.name}' se guardado:)."), file_path

st.title("Chat about PDF")
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    save_message, file_path = save_uploaded_file(uploaded_file)
    pdf_text = extract_text_from_pdf(uploaded_file)
    st.subheader("Extracted Text from PDF:")
    st.write(pdf_text)
    st.write(save_message)


    prompt = st.text_input("Enter your question about the PDF:")
    button = st.button("Ask")

    if button:
        if prompt:
            combined_prompt = f"{pdf_text}\n\nQuestion: {prompt}"
            response =ollama.generate (model='llama3.1', prompt=combined_prompt)
            st.markdown(response ["response"])
            
