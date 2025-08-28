import speech_recognition as sr
import pyttsx3
import os
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... 🎤")
        listener.pause_threshold = 1
        audio = listener.listen(source, phrase_time_limit=5)
        try:
            command = listener.recognize_google(audio)
            command = command.lower()
            print("You said:", command)
            return command
        except sr.UnknownValueError:
            return ""   # nothing understood
        except sr.RequestError:
            speak("Sorry, I cannot reach Google right now.")
            return ""

def run_assistant():
    command = take_command()

    if not command:   # if empty command
        speak("I didn't catch that. Please say again.")
        return

    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time}")

    elif "open notepad" in command:
        speak("Opening Notepad...")
        os.system("notepad")

    elif "open youtube" in command:
        speak("Opening YouTube...")
        webbrowser.open("https://www.youtube.com")

    elif "search" in command or "hey google" in command:
        query = command.replace("hey google","").replace("search","").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"Searching for {query} on Google")
            webbrowser.open(url)
        else:
            speak("What should I search for?")

    elif "bye" in command or "stop" in command:
        speak("Okay bye bye, see you soon!")
        exit()

    else:
        speak("I can only do: open Notepad, open YouTube, tell time, search Google, or exit.")

if __name__ == "__main__":
    speak("Hello! I am your Virtual Assistant. How can I help you?")
    while True:
        run_assistant()