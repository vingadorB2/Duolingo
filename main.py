import sounddevice as sd
import numpy as np
import random
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import MyMemoryTranslator
import time
import os
from gtts import gTTS
from playsound import playsound

duration = 5  # segundos de gravação
sample_rate = 44100
point = 0
level = 1

def fala(texto):

    tts = gTTS(text=texto, lang='pt-BR')
    tts.save('temp.mp3')
    playsound('temp.mp3')
    if os.path.exists('temp.mp3'):
        os.remove('temp.mp3')

print('╔═════════════════════════════╗')
print('║    B E M - V I N D O  !     ║')
print('╚═════════════════════════════╝')





time.sleep(2)
print("-")
print(f"Qual lingua você deseja se desafiar?")
while True:

    language = input('Escolha a língua (en, es, fr, de, ru): ').lower().strip()
    # Mapear as siglas curtas para códigos aceitos pelo MyMemoryTranslator / Google
    lang_map = {'en': 'en-GB', 'es': 'es-ES', 'fr': 'fr-FR', 'de': 'de-DE', 'ru': 'ru-RU'}
    if language not in lang_map:
        print('Idioma inválido. Digite uma das siglas: en, es, fr, de, ru')
        continue
    language_code = lang_map[language]

    difficult = input("Qual a dificuldade você quer: FACIL, MEDIO, DIFICIL:   ")

    easy = ["olá", "desculpe", "obrigado", "casa", "celular"]

    medium = ['Oi, prazer em te conhecer','Me desculpe, eu sinto muito','me empresta sua borracha?','Bem vindo, é bom ver você', 'Você quer sair comigo?']

    hard = ["não é culpa minha, você tem que acreditar em mim", "me empresta 5 dolares? eu vou devolver, eu prometo", "O plano é esse, alguém tem alguma duvida sobre?", "Está tarde, melhor eu ir para casa, até logo!"]

    if difficult == 'FACIL':
        difficult = easy
        break

    elif difficult == 'MEDIO':
        difficult = medium
        break

    elif difficult == 'DIFICIL':
        difficult = hard
        break
    else:
        print(f'Erro, comando errado, digita novamente')
        continue

for i in range(5):
    print('level:',   level)
    time.sleep(3)
    print(' ')
    print(f'Selecionando a frase...')
    print(' ')
    time.sleep(3)
    phrase = random.choice(difficult)
    print(phrase)
    print(f"Diga a frase no idioma correto quando aparecer o comando")
    time.sleep(4)
    print('-')
    print('-')
    print('-')

    print("Fale agora...")
    recording = sd.rec(
    int(duration * sample_rate), # o número de amostras a serem registradas
    samplerate=sample_rate,      # taxa de amostras
    channels=1,                  # 1 significa gravação mono
    dtype="int16")               # tipo de dados para as amostras registradas
    sd.wait()                      # aguardando o término da gravação


    wav.write("output.wav", sample_rate, recording)
    print("Gravação concluída, estou reconhecendo...")



    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language=language_code)
        print("Você disse:", text)

        # frase esperada em idioma escolhido
        expected = MyMemoryTranslator(source='pt-BR', target=language_code).translate(phrase)
        print(f" 🛠️  Forma correta em {language}:   {expected}")
        time.sleep(3)

        # compara a resposta do usuário com a frase correta em outro idioma
        if text.lower().strip() == expected.lower().strip():
            print(f'Correto! ✅ +1 ponto! OwO')
            point += 1
            level += 1
            print(' ')
        else:
            print(f'Resposta incorreta. ❌ (┬┬﹏┬┬)')
            level += 1
            print(' ')

    except sr.UnknownValueError:
        print("A fala não pôde ser reconhecida.")
    except sr.RequestError as e:
        print(f"Service error: {e}")


    except sr.UnknownValueError:    # - se o Google não conseguiu entender a fala devido a ruídos ou silêncio
        print("A fala não pôde ser reconhecida.")
    except sr.RequestError as e:    # - se não houver conexão com a Internet ou a API estiver indisponível
        print(f"Service error: {e}")

print('resultados...')
time.sleep(3)
print(' ')
if point < 3:
    print('Você ganhou ', point, 'pontos... 〒▽〒')
else:
    print('Você ganhou', point, 'pontos! o((>ω< ))o 🎉')