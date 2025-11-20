import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import subprocess
import time

engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""

def execute_command(command):
    # ✅ Apps
    if "notepad" in command:
        speak("Opening Notepad")
        subprocess.Popen("notepad.exe")
    elif "chrome" in command:
        speak("Opening Google Chrome")
        subprocess.Popen("chrome.exe")
    elif "calculator" in command:
        speak("Opening Calculator")
        subprocess.Popen("calc.exe")
    elif "paint" in command:
        speak("Opening Paint")
        subprocess.Popen("mspaint.exe")
    elif "word" in command:
        speak("Opening Microsoft Word")
        os.startfile(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE")
    elif "excel" in command:
        speak("Opening Microsoft Excel")
        os.startfile(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE")
    elif "powerpoint" in command:
        speak("Opening Microsoft PowerPoint")
        os.startfile(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE")
    elif "recycle bin" in command:
        speak("Opening Recycle Bin")
        os.startfile("shell:RecycleBinFolder")
    elif "file explorer" in command:
        speak("Opening File Explorer")
        subprocess.Popen("explorer.exe")

    # ✅ Music
    elif "play music" in command:
        speak("Playing music")
        music_dir = r"C:\Users\Public\Music"  # Change to your music folder
        songs = os.listdir(music_dir)
        if songs:
            os.startfile(os.path.join(music_dir, songs[0]))
        else:
            speak("No music files found")
    # ✅ Websites
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")

    elif "whatsapp" in command:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    elif "google" in command:
        query = command.replace("google", "").strip()
        if query:
            speak(f"Searching Google for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

    elif "wikipedia" in command:
        query = command.replace("wikipedia", "").strip()
        if query:
            speak(f"Searching Wikipedia for {query}")
            webbrowser.open(f"https://en.wikipedia.org/wiki/{query}")
        else:
            speak("Opening Wikipedia")
            webbrowser.open("https://en.wikipedia.org")

    # ✅ Technical Websites
    elif "canva" in command:
        speak("Opening Canva")
        webbrowser.open("https://www.canva.com")
    elif "deepseek" in command:
        speak("Opening DeepSeek")
        webbrowser.open("https://deepseek.com")
    elif "glm" in command:
        speak("Opening GLM AI")
        webbrowser.open("https://glm.ai")
    elif "codepen" in command:
        speak("Opening CodePen")
        webbrowser.open("https://codepen.io")
    elif "lovable" in command:
        speak("Opening Lovable AI")
        webbrowser.open("https://lovable.dev")
    elif "chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    # ✅ Entertainment / Sports
    elif "jio cinema" in command or "jio hostar" in command or "hotstar" in command:
        speak("Opening JioCinema / Hotstar")
        webbrowser.open("https://www.jiocinema.com")
    elif "espn" in command:
        speak("Opening ESPN Sports")
        webbrowser.open("https://www.espn.com")
    elif "cricbuzz" in command:
        speak("Opening Cricbuzz for Cricket")
        webbrowser.open("https://www.cricbuzz.com")
    elif "premier league" in command:
        speak("Opening Premier League Website")
        webbrowser.open("https://www.premierleague.com")
    elif "nba" in command:
        speak("Opening NBA Website")
        webbrowser.open("https://www.nba.com")

    # ✅ Food & Shopping
    elif "zomato" in command:
        speak("Opening Zomato")
        webbrowser.open("https://www.zomato.com")
    elif "swiggy" in command:
        speak("Opening Swiggy")
        webbrowser.open("https://www.swiggy.com")
    elif "amazon" in command:
        speak("Opening Amazon")
        webbrowser.open("https://www.amazon.in")
    elif "flipkart" in command:
        speak("Opening Flipkart")
        webbrowser.open("https://www.flipkart.com")


    # ✅ System
    elif "shutdown" in command:
        speak("Shutting down the system")
        os.system("shutdown /s /t 5")
    elif "restart" in command:
        speak("Restarting the system")
        os.system("shutdown /r /t 5")
    elif "log out" in command:
        speak("Logging out")
        os.system("shutdown -l")

    # ✅ Exit
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("Sorry, I don't know how to do that yet.")

def main():
    speak("Hello! I am your assistant. How can I help you?")
    while True:
        command = listen()
        if command:
            execute_command(command)
        time.sleep(1)

if __name__ == "__main__":
    main()
