import tkinter as tk
from tkinter import messagebox
from langdetect import detect, DetectorFactory

# Para resultados consistentes
DetectorFactory.seed = 0

# Diccionario de códigos de idioma comunes
idiomas = {
    'en': 'Inglés',
    'es': 'Español',
    'fr': 'Francés',
    'de': 'Alemán',
    'it': 'Italiano',
    'pt': 'Portugués',
    'nl': 'Neerlandés',
    'ru': 'Ruso',
    'zh-cn': 'Chino (simplificado)',
    'ja': 'Japonés',
    'ar': 'Árabe'
}

# Función para detectar idioma
def detectar_idioma():
    texto = entrada.get("1.0", tk.END).strip()
    if not texto:
        messagebox.showwarning("Entrada vacía", "Por favor, escribe algún texto.")
        return
    try:
        codigo = detect(texto)
        nombre_idioma = idiomas.get(codigo, f"Idioma desconocido ({codigo})")
        resultado.set(f"🌍 Idioma detectado: {nombre_idioma}")
    except Exception as e:
        resultado.set(f"❌ Error al detectar el idioma: {e}")

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Detector de Idioma")
ventana.geometry("500x300")
ventana.resizable(False, False)

tk.Label(ventana, text="Escribe un texto para detectar el idioma:", font=("Arial", 14)).pack(pady=10)

entrada = tk.Text(ventana, height=5, width=50, font=("Arial", 12))
entrada.pack(pady=5)

tk.Button(ventana, text="Detectar Idioma", command=detectar_idioma, font=("Arial", 12)).pack(pady=10)

resultado = tk.StringVar()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12), fg="blue").pack(pady=10)

ventana.mainloop()
