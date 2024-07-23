import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random
import psutil
import cv2
import subprocess


engine=pyttsx3.init('sapi5')
voices=engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice',voices[1].id)



def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning")
    elif hour>=12 and hour<18:
        speak("good afternnon!")
    else:
        speak("good evening!")

    speak("I am jarvis sir. please tell me how may I help you")

def takeCommand():
    # It takes microphone input from the user and returns string output

    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.....")
        r.pause_threshold=1
        audio=r.listen(source)

    try:
        print("Recognizing......")
        query=r.recognize_google (audio,language='en-in')
        print(f"user said:{query}\n")
    except Exception as e:
        # print(e)

        print("Say that again please......")
        speak("Say that again please......")
        return "None"
    return query

def stopMusic(process_name):
    for proc in psutil.process_iter(['pid', 'name']):
        if proc.info['name'].lower() == process_name.lower():
            proc.terminate()



def open_camera():
    # Open the default camera (usually the built-in webcam)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Failed to capture image.")
            break

        # Display the resulting frame
        cv2.imshow('Camera', frame)

        # Break the loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # When everything is done, release the capture and close windows
    cap.release()
    
def close_camera():
    cv2.destroyAllWindows()   


def open_app(app_name):
    apps = {
         'word': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE',
        'excel': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE',
        'powerpoint': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE',
        'onenote': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\ONENOTE.EXE',
        'notepad': 'notepad.exe',
        'calculator': 'calc.exe',
        'chrome': 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
        'spotify':'Spotify.exe'
        # Add process names for other apps if necessary
    }
    
    if app_name in apps:
        app_path = apps[app_name]
        if os.path.exists(app_path) or app_path in ['notepad.exe', 'calc.exe','Spotify.exe']:  # Some apps like notepad and calc don't need full paths
            subprocess.Popen([app_path])
            speak(f"{app_name.capitalize()} is now open.")
        else:
            speak(f"Path to {app_name} does not exist.")
    else:
        speak(f"Sorry, I don't know how to open {app_name}.")

def close_app(app_name):
    app_processes = {
         'word': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE',
        'excel': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE',
        'powerpoint': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE',
        'onenote': 'C:\\Program Files\\Microsoft Office\\root\\Office16\\ONENOTE.EXE',
        'notepad': 'notepad.exe',
        'calculator': 'calc.exe',
        'chrome': 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
        # 'spotify':'Spotify.exe'
        # Add process names for other apps if necessary
    }

    if app_name in app_processes:
        process_name = app_processes[app_name]
        for proc in psutil.process_iter(['pid', 'name']):
            if proc.info['name'].lower() == process_name.lower():
                proc.terminate()
                speak(f"{app_name.capitalize()} is now closed.")
    else:
        speak(f"Sorry, I don't know how to close {app_name}.")

if __name__=="__main__":
    speak("welcome to jarvis")
    wishMe()
    while True:
        query=takeCommand().lower()
        
    
        if 'wikipedia' in query:
            speak('searching wikipedia......')
            query=query.replace("wikipedia","")
            results=wikipedia.summary(query,sentences=2)
            speak("According to wikipedia")
            print(results)
            speak(results)
        
        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open stack overflow' in query:
            webbrowser.open("stackoverflow.com")

        elif 'play music' in query:
            music_dir = 'C:\\Users\\kasik\\OneDrive\\Desktop\\Songs'
            songs = os.listdir(music_dir)
            random_song = random.choice(songs)
            print(f"Playing : {random_song}")
            os.startfile(os.path.join(music_dir,random_song))
        
        elif 'stop music' in query:
            # Replace 'vlc.exe' with the actual process name of your music player
            stopMusic('Microsoft.Media.Player.exe')

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Sir, the time is {strTime} ")
            speak(f"Sir, the time is {strTime} ")

        elif 'open code' in query:
            codepath = "C:\\Users\\kasik\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codepath)

        elif 'open camera' in query:
            open_camera()

        elif 'close camera' in query:
            close_camera()

        elif 'open word' in query:
            open_app('word')

        elif 'close word' in query:
            close_app('word')

        elif 'open excel' in query:
            open_app('excel')

        elif 'close excel' in query:
            close_app('excel')

        elif 'open powerpoint' in query:
            open_app('powerpoint')

        elif 'close powerpoint' in query:
            close_app('powerpoint')

        elif 'open notepad' in query:
            open_app('notepad')

        elif 'close notepad' in query:
            close_app('notepad')

        elif 'open calculator' in query:
            open_app('calculator')

        elif 'close calculator' in query:
            close_app('calculator')

        elif 'open chrome' in query:
            open_app('chrome')

        elif 'close chrome' in query:
            close_app('chrome')

        elif 'open spotify' in query:
            open_app('spotify')

        elif 'close_spotify' in query:
            close_app('spotify')

        elif 'jarvis please quit' in query:
            exit()
        else:
            speak(query)
            speak("Would you want to know anything otherwise tell the command jarvis please quit.")
