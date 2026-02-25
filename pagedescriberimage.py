import ollama
import streamlit as st
import os

st.title("Helper to Image Describer")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption='Uploaded Image.', use_column_width=True)

    
    temp_path = os.path.join("temp_" + uploaded_file.name)
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    
    response = ollama.chat(
        model='llava:7b',
        messages=[
            {"role": "system", "content": "You are a describer of image"},
            {"role": "user", "content": "Describe this image", "images": [temp_path]}
        ]
    )

    
    st.write(response['message']['content'])
    print(response['message']['content'])
