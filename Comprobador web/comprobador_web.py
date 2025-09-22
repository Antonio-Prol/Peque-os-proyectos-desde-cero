import tkinter as tk
from urllib.request import urlopen
from urllib.error import URLError, HTTPError

# Función para comprobar el estado del sitio web
def comprobar_conectividad():
    url = entrada_url.get()
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url  # Añadir protocolo si falta

    try:
        respuesta = urlopen(url)
        codigo = respuesta.getcode()
        if codigo == 200:
            resultado.set("✅ El sitio está disponible (Código 200)")
        else:
            resultado.set(f"⚠️ El sitio respondió con código: {codigo}")
    except HTTPError as e:
        resultado.set(f"❌ Error HTTP: {e.code}")
    except URLError as e:
        resultado.set(f"❌ No se pudo conectar: {e.reason}")
    except Exception as e:
        resultado.set(f"❌ Error inesperado: {str(e)}")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Comprobador de Conectividad Web")
ventana.geometry("500x200")
ventana.resizable(False, False)

# Etiqueta y campo de entrada
tk.Label(ventana, text="Introduce la dirección web:", font=("Arial", 12)).pack(pady=10)
entrada_url = tk.Entry(ventana, width=50, font=("Arial", 12))
entrada_url.pack()

# Botón para comprobar
tk.Button(ventana, text="Comprobar", command=comprobar_conectividad, font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=10)

# Resultado
resultado = tk.StringVar()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12), fg="blue").pack(pady=10)

# Ejecutar la aplicación
ventana.mainloop()
