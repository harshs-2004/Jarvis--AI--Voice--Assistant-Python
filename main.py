import speech_recognition as sr
import webbrowser
import pyttsx3


print(sr.Microphone.list_microphone_names())

recognizer=sr.Recognizer()
engine =pyttsx3.init()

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
     elif "open chatgpt" in c .lower():
          webbrowser.open("https://chatgpt.com")               
     
if __name__ == "__main__":

     speak("initializing Jarvis....")
     while True:
          r=sr.Recognizer()

          print("recognizing...")
          try:
               with sr.Microphone() as source:
                    print("listening...")
                    audio=r.listen(source,timeout=5,phrase_time_limit=5)
               word=r.recognize_google(audio)
               if(word.lower()=="jarvis"):
                    speak("yes how may i help you")
                    #listern for command
                    with sr.Microphone() as source:
                         print("Jarvis active...")
                         audio=r.listen(source)
                         command =r.recognize_google(audio)

                         processCommand(command)

          except Exception as e:
               print("Error; {0}".format(e))           