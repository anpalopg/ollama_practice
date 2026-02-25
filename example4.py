import sys


# Este ejemplo muestra cómo ejecutar código generado por un modelo de lenguaje (en este caso, "llama3.1") y capturar su salida para mostrarla en una aplicación Streamlit. El código generado se ejecuta dentro de un bloque try-except para manejar posibles errores, y la salida se muestra utilizando st.markdown().
st.title("Ollama Chat")
prompt = st.text_input("Enter your message:")
button_clicked = st.button("Send")

if button_clicked and prompt:
    if prompt:
        while True:
            response = ollama.generate(model="llama3.1", prompt=prompt)
            
            old_stdout = sys.stdout
            sys.stdout = sys.__stdout__

            code = response["response"]
            try:
                exec(code)
            except Exception as e:
                print(f"Error executing code: {e}")
            finally:
                sys.stdout = old_stdout


            sys.stdout.flush()
            output = sys.stdout.getvalue()
            st.markdown(output)
            st.write(response)

            if "error executing code" in output:
                prompt = st.text_input("Enter your message:", value=prompt)
            else:
                break
            
{code}