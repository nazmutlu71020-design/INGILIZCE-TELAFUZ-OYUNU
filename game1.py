import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
recognizer = sr.Recognizer()
duration = 5 # kayıt saniyeleri
sample_rate = 44100
lives = 3
score = 0

level = input("lütfen zorluk seviyesini seçer misinnn? kolay, orta veya zor seçtikten hemen sonra oyuna başlıcaksın hazır ol!")
levels = {
    "kolay": ["kedi", "köpek", "güzel", "süt", "uyku"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal gücü"]
    }
while level not in levels:
    print("Geçersiz seviye. Tekrar deneyin.")
    level = input(">>> ").lower()

words = levels[level]

#Canın 0'dan büyük ise while döngüsü yani oyun devam eder 
while lives > 0:
    word = random.choice(words) #tek bir kelime
    print("**********************************************")
    print(f"Lütfen konuşunuz söyleyeceğiniz kelime {word}")
    print(f'Kalan canın:{lives}')
    recording = sd.rec(int(duration * sample_rate),
                        samplerate=sample_rate,
                        channels=1,
                        dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
   
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        spoken = recognizer.recognize_google(audio, language="en-US").lower()
        print("Şunu söylediniz:", spoken)
        #spoken değişkeni kullanıcının mikrofondan söylediği kelimeyi temsil eder. 

         #translator ile çeviri yapabiliriz
        translator = Translator()
        kelimenincevirisi = translator.translate(word, dest="en" )
        print("Doğru kelime ", kelimenincevirisi.text)

        if spoken == kelimenincevirisi.text:
            print("Aferin ^^ ")
            score += 10
            if score == 50:
                print("50 puana ulaştın muhteşemsin süpersin !!!!!!!")
                break
        else:
            
            lives -= 1
    except:
        print("Kelime duyulurken hata oldu")
