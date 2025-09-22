import tkinter as tk
from tkinter import filedialog, messagebox

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Editor de Texto")
ventana.geometry("800x600")

# Crear campo de texto
texto = tk.Text(ventana, wrap="word", font=("Arial", 12))
texto.pack(expand=True, fill="both")

# Funciones para abrir y guardar archivos
def abrir_archivo():
    ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt")])
    if ruta:
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
                texto.delete(1.0, tk.END)
                texto.insert(tk.END, contenido)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

def guardar_archivo():
    ruta = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Archivos de texto", "*.txt")])
    if ruta:
        try:
            contenido = texto.get(1.0, tk.END)
            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write(contenido)
            messagebox.showinfo("Guardado", "Archivo guardado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

# Crear barra de botones
barra = tk.Frame(ventana)
barra.pack(fill="x")

btn_abrir = tk.Button(barra, text="Abrir", command=abrir_archivo)
btn_abrir.pack(side="left", padx=5, pady=5)

btn_guardar = tk.Button(barra, text="Guardar", command=guardar_archivo)
btn_guardar.pack(side="left", padx=5, pady=5)

btn_salir = tk.Button(barra, text="Salir", command=ventana.quit)
btn_salir.pack(side="right", padx=5, pady=5)

# Ejecutar la aplicación
ventana.mainloop()
