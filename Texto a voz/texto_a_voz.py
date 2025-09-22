

from gtts import gTTS
import os

def texto_a_audio():
    texto = input("📝 Escribe el texto que quieres convertir a voz:\n")
    if not texto.strip():
        print("⚠️ No se ha ingresado texto.")
        return

    idioma = "es"  # Puedes cambiar a 'en' para inglés, 'fr' para francés, etc.
    nombre_archivo = "voz_generada.mp3"

    try:
        tts = gTTS(text=texto, lang=idioma)
        tts.save(nombre_archivo)
        print(f"✅ Audio guardado como: {nombre_archivo}")
        os.system(f"start {nombre_archivo}")  # Reproduce el archivo en Windows
    except Exception as e:
        print(f"❌ Error al generar el audio: {e}")

if __name__ == "__main__":
    texto_a_audio()
