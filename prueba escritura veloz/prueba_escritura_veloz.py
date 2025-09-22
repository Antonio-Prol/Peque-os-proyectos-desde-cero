import tkinter as tk
from tkinter import messagebox
import random
import time

# Frases de prueba
frases = [
    "La familia es el pilar de la sociedad.",
    "El respeto se gana con acciones.",
    "La tradición no es debilidad, es identidad.",
    "La ley existe para protegernos a todos.",
    "La verdad no necesita adornos."
]

# Variables globales
inicio_tiempo = 0
frase_actual = ""

# Función para iniciar la prueba
def iniciar_prueba():
    global inicio_tiempo, frase_actual
    frase_actual = random.choice(frases)
    frase_label.config(text=frase_actual)
    entrada.delete(0, tk.END)
    resultado_label.config(text="")
    inicio_tiempo = time.time()

# Función para verificar la escritura
def verificar():
    global inicio_tiempo
    texto_usuario = entrada.get()
    tiempo_final = time.time()
    tiempo_total = round(tiempo_final - inicio_tiempo, 2)

    if texto_usuario.strip() == frase_actual:
        resultado_label.config(text=f"✅ ¡Correcto! Tiempo: {tiempo_total} segundos", fg="green")
    else:
        resultado_label.config(text="❌ Texto incorrecto. Intenta de nuevo.", fg="red")

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("🖊️ Prueba de Escritura Veloz")
ventana.geometry("600x300")
ventana.resizable(False, False)

tk.Label(ventana, text="Presiona el botón para comenzar la prueba:", font=("Arial", 14)).pack(pady=10)
tk.Button(ventana, text="Iniciar", command=iniciar_prueba, font=("Arial", 12)).pack(pady=5)

frase_label = tk.Label(ventana, text="", font=("Arial", 12), wraplength=500, justify="center")
frase_label.pack(pady=10)

entrada = tk.Entry(ventana, width=60, font=("Arial", 12))
entrada.pack(pady=5)

tk.Button(ventana, text="Verificar", command=verificar, font=("Arial", 12)).pack(pady=10)

resultado_label = tk.Label(ventana, text="", font=("Arial", 12))
resultado_label.pack(pady=10)

ventana.mainloop()
