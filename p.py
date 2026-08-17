import speech_recognition as sr
import pyttsx3
import tkinter as tk
from tkinter import Label, Button

# Initialize the recognizer
r = sr.Recognizer()

# Function to convert text to speech
def SpeakText(command):
    engine = pyttsx3.init()
    engine.say(command)
    engine.runAndWait()

# Function to Start Listening
def Listen():
    try:
        with sr.Microphone() as source:
            lbl.config(text="Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source)
            MyText = r.recognize_google(audio)
            MyText = MyText.lower()
            lbl.config(text="Did You Say: " + MyText)
            SpeakText(MyText)
    except sr.UnknownValueError:
        lbl.config(text="Sorry, I couldn't understand!")
    except sr.RequestError:
        lbl.config(text="Could not request results from Google API")

# GUI Interface
root = tk.Tk()
root.title("Speech Recognition AI")
root.geometry("500x400")
root.config(bg="#1e1e2d")

lbl = Label(root, text="Welcome to Your AI Agent", font=("Arial", 18), bg="#1e1e2d", fg="white")
lbl.pack(pady=40)

btn = Button(root, text="🎙️ Start Listening", font=("Arial", 14), command=Listen, bg="#FF6347", fg="white", padx=20, pady=10)
btn.pack(pady=20)

exit_btn = Button(root, text="❌ Exit", font=("Arial", 14), command=root.quit, bg="red", fg="white", padx=20, pady=10)
exit_btn.pack(pady=10)

root.mainloop()