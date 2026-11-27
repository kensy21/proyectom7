import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 7# segundos de grabación
sample_rate = 44100

cont = 0
intentos = 0

palabras = [
    "casa",
    "agua",
    "comida",
    "escuela",
    "familia",
    "amigo",
    "madre",
    "padre",
    "hermano",
    "libro",
    "mesa",
    "silla",
    "puerta",
    "ventana",
    "sol",
    "luna",
    "árbol",
    "flor",
    "perro",
    "gato"
]

while True:
    pala = random.choice(palabras)

    print("===============================")
    print("La palabra atraducir en ingles es", pala)
    print("===============================")


    print("Habla ahora....")
    recording = sd.rec(
        int(duration * sample_rate), # el número de muestras a grabar
            samplerate=sample_rate,      # tasa de muestreo
            channels=1,                  # 1 significa grabación mono
            dtype="int16")               # tipo de datos para las muestras grabadas
    sd.wait()  # esperando a que termine la grabación

    wav.write("output.wav", sample_rate, recording)
    print("Grabación completa, ahora reconociendo...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en")
        print("Dijiste:", text)

    except sr.UnknownValueError:             # - si Google no pudo entender el habla debido a ruido o silencio
        print("No se pudo reconocer el habla.")
    except sr.RequestError as e:             # - si no hay conexión a Internet o la API no está disponible
        print(f"Error del servicio: {e}")

    

    translator = Translator()
    translated = translator.translate(pala, dest="en")# el 'en' aquí es un código para Inglés
    print("La Traducción correcta es:", translated.text)

    translated = str(translated)
    text = str(text)

    if translated.lower().strip() == text.lower().strip():
        print("===========================")
        print("dijiste la palabra correctamente te ganaste 1 punto")
        cont += 1
        intentos += 1
        print("llevas", intentos, "y llevas", cont,"puntos")

    elif cont == 10 or intentos == 10:
        print("===========================")
        print("LLegaste al limite hiciste un recorod de", cont,"punto en", intentos,"intentos")

        break

    else:
        print("===========================")
        intentos += 1
        print("vuleve a intentarlo te quedan",10 - intentos)
        

    continuar = input("quieres continuar??")

    if continuar in "no":
        print("===========================")
        print("nos vemos despues")
        break

    else:
        continue





