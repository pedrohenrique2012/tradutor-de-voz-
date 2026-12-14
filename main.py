import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5  # segundos de gravação
sample_rate = 44100

# Bônus 1: Exibe a lista de idiomas compatíveis
print("📋 Idiomas disponíveis:")
print("en - Inglês | es - Espanhol | it - Italiano | pt - Português")
print("ru - Russo  | id - Indonésio| pl - Polonês  | tr - Turco\n")

# Bônus 2: Loop para traduzir várias frases sem reiniciar o programa
while True:
    print("🎙 Fale agora...")
    recording = sd.rec(
        int(duration * sample_rate),  # o número de amostras a serem registradas
        samplerate=sample_rate,       # taxa de amostras
        channels=1,                   # 1 significa gravação mono
        dtype="int16"                 # tipo de dados para as amostras registradas
    )
    sd.wait()  # aguardando o término da gravação

    wav.write("output.wav", sample_rate, recording)
    print("✅ Gravação concluída, estou reconhecendo...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="pt-BR")
        print("📝 Você disse:", text)

        # Pergunta o idioma e traduz usando a variável 'lang'
        lang = input("Para qual idioma devo traduzir? (ex.: 'en' – inglês, 'es' – espanhol): ")
        translator = Translator()
        translated = translator.translate(text, dest=lang)
        print(f"🌍 Tradução para {lang}:", translated.text)

    except sr.UnknownValueError:
        print("A fala não pôde ser reconhecida.")
    except sr.RequestError as e:
        print(f"Service error: {e}")

    # Pergunta se deseja gravar e traduzir novamente
    continuar = input("\nDeseja traduzir outra frase? (s/n): ").lower()
    if continuar != 's':
        print("Encerrando o tradutor. Até mais!")
        break
