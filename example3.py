import io 
import sys


# este ejemplo muestra como capturar la salida de un código ejecutado con exec() y luego mostrarla en la aplicación Streamlit. En este caso, se ejecuta un código que imprime "Hello, World!" y se captura esa salida para mostrarla posteriormente.

old_stdout = sys.stdout
new_stdout = io.StringIO()

code="""print("Hello, World!")
"""

try:
    sys.stdout = new_stdout
    exec(code)
    output = new_stdout.getvalue()
finally:
    sys.stdout = old_stdout
print("Captured Output:")
print(output)

