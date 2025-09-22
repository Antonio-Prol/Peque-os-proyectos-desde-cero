import tkinter as tk
from tkinter import messagebox
import pandas as pd
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Descargar recursos de NLTK
nltk.download('stopwords')

# Cargar datos
df = pd.read_csv("netflix_titles.csv")
df.fillna('', inplace=True)

# Crear columna combinada de características
def limpiar_texto(texto):
    texto = re.sub(r'\W+', ' ', texto)
    return texto.lower()

df['features'] = df['cast'] + ' ' + df['director'] + ' ' + df['country'] + ' ' + df['listed_in'] + ' ' + df['description']
df['features'] = df['features'].apply(limpiar_texto)

# Vectorización
vectorizer = TfidfVectorizer(stop_words=stopwords.words('english'))
tfidf_matrix = vectorizer.fit_transform(df['features'])

# Función de recomendación
def obtener_recomendaciones(titulo):
    titulo = titulo.lower()
    coincidencias = df[df['title'].str.lower() == titulo]
    if coincidencias.empty:
        return ["No se encontró esa película o serie."]
    idx = coincidencias.index[0]
    similitudes = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
    indices_similares = similitudes.argsort()[-6:-1][::-1]
    return df.iloc[indices_similares]['title'].tolist()

# GUI con tkinter
def recomendar():
    entrada_usuario = entrada.get()
    if not entrada_usuario.strip():
        messagebox.showwarning("Entrada vacía", "Por favor, escribe una película o serie.")
        return
    recomendaciones = obtener_recomendaciones(entrada_usuario)
    resultado.set("\n".join(recomendaciones))

# Interfaz
ventana = tk.Tk()
ventana.title("🎬 Recomendador de Netflix")
ventana.geometry("600x350")
ventana.resizable(False, False)

tk.Label(ventana, text="¿Qué te gustó en Netflix?", font=("Arial", 14)).pack(pady=10)
entrada = tk.Entry(ventana, width=50, font=("Arial", 12))
entrada.pack(pady=5)

tk.Button(ventana, text="Recomiéndame algo", command=recomendar, font=("Arial", 12)).pack(pady=10)

resultado = tk.StringVar()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12), wraplength=500, justify="left").pack(pady=10)

ventana.mainloop()
