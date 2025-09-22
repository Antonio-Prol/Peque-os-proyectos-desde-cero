import time
import random
import webbrowser
from datetime import datetime

# Cargar enlaces desde el archivo
def cargar_enlaces(ruta):
    try:
        with open(ruta, 'r') as archivo:
            enlaces = [linea.strip() for linea in archivo if linea.strip()]
        return enlaces
    except FileNotFoundError:
        print("❌ Archivo 'youtube_links.txt' no encontrado.")
        return []

# Configurar la hora de la alarma
def configurar_alarma():
    while True:
        hora = input("⏰ Ingresa la hora de la alarma (formato HH:MM, 24h): ")
        try:
            alarma = datetime.strptime(hora, "%H:%M").time()
            return alarma
        except ValueError:
            print("⚠️ Formato incorrecto. Usa HH:MM (ej. 07:30)")

# Esperar hasta que llegue la hora
def esperar_hasta(alarma):
    print(f"🕒 Esperando hasta las {alarma.strftime('%H:%M')}...")
    while True:
        ahora = datetime.now().time()
        if ahora.hour == alarma.hour and ahora.minute == alarma.minute:
            break
        time.sleep(10)

# Reproducir enlace aleatorio
def activar_alarma(enlaces):
    if not enlaces:
        print("⚠️ No hay enlaces disponibles para reproducir.")
        return
    enlace = random.choice(enlaces)
    print(f"🎶 Reproduciendo: {enlace}")
    webbrowser.open(enlace)

# Programa principal
def main():
    enlaces = cargar_enlaces("youtube_links.txt")
    if not enlaces:
        return
    alarma = configurar_alarma()
    esperar_hasta(alarma)
    activar_alarma(enlaces)

if __name__ == "__main__":
    main()
