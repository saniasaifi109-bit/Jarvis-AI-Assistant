import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary

recognizer=sr.Recognizer()
engine=pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musiclibrary.music[song]
        webbrowser.open(link)

if __name__=="__main__":
    speak("initializing jarvis..")
    while True:
        r=sr.Recognizer()
        
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("listening..")
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word=r.recognize_google(audio) 
            print("you said",word)  
            if(word.lower() == "jarvis"):
                speak("Ya")
                #listen for command
                with sr.Microphone() as source:
                    print("jarvis active...")
                    audio = r.listen(source)
                    command=r.recognize_google(audio)

                    processcommand(command)
        except Exception as e:
            print("error; {0}".format(e))

