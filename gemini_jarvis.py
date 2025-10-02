import google.generativeai as genai
import pyttsx3 as tts
import speech_recognition as sr
import datetime
import wikipedia
import os
import webbrowser
import re
import pyautogui
import time


My_key="AIzaSyCSkpY7I5bNdhvHsU0FHkPN8V8AhKp3dAw"
genai.configure(api_key=My_key)
model = genai.GenerativeModel("gemini-2.0-flash")


applications={
    "chrome":r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "Code":r"C:\Users\Aditya Pandey\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "excel":r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "document":r"C:\Program Files\Notepad++\notepad++.exe",
}

websites={
    "google":r"google.com",
    "amazon":r"amazon.com",
    "instagram":r"instagram.com",
    "youtube":r"youtube.com"
}




engine=tts.init('sapi5')
voices=engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)



def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def Wishme():
    hour=int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning")
    elif 12 <= hour < 16:
        speak("Good Afternoon")
    else:
        speak("Good Evening")
    speak("I am Avilio , How may I assist you today?")

def takeCommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.energy_threshold=400
        r.pause_threshold=1
        audio=r.listen(source)

    try:
        print("Recognizing")
        query=r.recognize_google(audio,language='en-in')
        print(f"User said:{query}\n")
    except Exception as e:
        speak("I could not get you, please repeat")
        return "None"
    return query

def clean_regex(text):
    return re.sub(r"[^a-zA-Z0-9\s.,?!]","",text)

def write_in_notepad():
    speak("Please tell me what to write")
    while True:
        note=takeCommand().lower()
        if "stop generating" in note:
            speak("We are done!")
            break
        pyautogui.write(note,interval=0.1)
        pyautogui.press("enter")
        
def start_app(query):
    global applications
    words=query.split()
    for word in words:
        if word in applications:
            app_path=applications[word]
            os.startfile(app_path)
            speak(f"Opening {word}")
           
        if word=="document":
            time.sleep(1)
            write_in_notepad()
            return
def open_website(query):
    global websites
    words=query.split()
    for word in words:
        if word in websites:
            url=websites[word]
            webbrowser.open(url)
            speak(f"Opening {word} website")
            return


My_key="AIzaSyCSkpY7I5bNdhvHsU0FHkPN8V8AhKp3dAw"
genai.configure(api_key=My_key)
model = genai.GenerativeModel("gemini-2.0-flash")

if __name__=="__main__":
    Wishme()
    while True:
       
       query=takeCommand().lower()
       
       if "open" in query:
           open_website(query)
           speak(f"Task accomplished")
       
        
       elif "start" in query:
            start_app(query)
            speak(f"Task accomplished")
      
       elif "wikipedia" in query:
            speak("Searching Wikipedia")
            query=query.replace("wikipedia","")
            result_wiki=wikipedia.summary(query,sentences=2)
            print(result_wiki)
            speak(result_wiki)

       elif "the time" in query:
           strTime=datetime.datetime.now().strftime("%H:%M:%S")
           speak(f"Current time is: {strTime}")
    

       elif "exit" in query:
            break
       
       else:
            response=model.generate_content(query,generation_config={"max_output_tokens":80})
            result=response.text
            text_query=clean_regex(result)
            print(text_query)
            speak(f"{text_query}")