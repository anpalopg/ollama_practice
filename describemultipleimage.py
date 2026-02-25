import ollama
import streamlit as st
import os


def save_uploaded_file(uploaded_file):
    save_path =os.getcwd()    
    file_path = os.path.join(save_path, uploaded_file.name)


    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return st.success(f"saved file:{uploaded_file.name} to {save_path}")

st.title("Helper to Image Describer")

uploaded_files = st.file_uploader("Choose images...", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

print(uploaded_files)
if len(uploaded_files) !=0:
    for uploaded_file in uploaded_files:
        save_uploaded_file(uploaded_file)
        print(uploaded_file.name)
        print(type(uploaded_file.name))

        st.image(uploaded_file, caption='Uploaded Image.', use_column_width=True)


        response = ollama.chat(
            model='llava:7b',
            messages=[
                {"role": "system", "content": "You are a describer of image"},
                {"role": "user", "content": "Describe this image", "images": [uploaded_file.name]}
            ]
        )   

        st.write(response['message']['content'])
        print(response['message']['content'])