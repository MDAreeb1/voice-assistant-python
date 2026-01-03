import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
# import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
# newsapi = "72a2fe0bf0e24e458f0432900b5ebf1f"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startwith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    # elif "news" in c.lower():
    #     r = requests.get("")



if __name__ == "__main__":
    speak("jarvis")
    while True:
        # Listen for the wake word "jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        print("recognizing....") 
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Ya")
                # Listen for command 
                with sr.Microphone() as source:
                    print("Jarvis active..")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

            
        except Exception as e:
            print("Error; {0}".format(e))
