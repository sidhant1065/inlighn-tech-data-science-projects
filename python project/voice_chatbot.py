"""Simple voice-activated chatbot for the INLIGHN TECH internship."""
import datetime
import webbrowser
from pathlib import Path
from urllib.parse import quote_plus

NOTES = Path(__file__).with_name("notes.txt")

def speak(message, voice=True):
    print("Assistant:", message)
    if voice:
        try:
            import pyttsx3
            engine = pyttsx3.init()
            engine.say(message)
            engine.runAndWait()
        except Exception:
            print("(Voice playback unavailable.)")

def wishMe(voice=True):
    hour = datetime.datetime.now().hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 17 else "Good evening"
    speak(greeting + "! How can I help you?", voice)

def takeCommand(voice=True):
    if not voice:
        return input("You: ").strip()
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        recognizer.pause_threshold = 0.8
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command
    except Exception as error:
        print("Voice input unavailable:", error)
        return input("Type your command instead: ").strip()

def handle_command(command, voice=True):
    text = command.strip()
    lower = text.lower()
    if lower in ("exit", "quit", "stop", "goodbye"):
        speak("Goodbye!", voice)
        return False
    if lower in ("hello", "hi", "hey"):
        speak("Hello! How can I help?", voice)
    elif "time" in lower and not lower.startswith("search"):
        speak(datetime.datetime.now().strftime("The time is %I:%M %p"), voice)
    elif lower == "date" or lower == "what is the date":
        speak(datetime.date.today().strftime("%d %B %Y"), voice)
    elif lower == "open google":
        webbrowser.open("https://www.google.com")
        speak("Opening Google.", voice)
    elif lower == "open youtube":
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.", voice)
    elif lower.startswith("search wikipedia "):
        topic = text[len("search wikipedia "):].strip()
        try:
            import wikipediaapi
            wiki = wikipediaapi.Wikipedia(user_agent="StudentVoiceChatbot/1.0 (educational demonstration)", language="en")
            page = wiki.page(topic)
            speak(page.summary[:500] if page.exists() else "I couldn't find that page.", voice)
        except Exception:
            speak("Wikipedia could not be reached. Try again later.", voice)
    elif lower.startswith("search "):
        query = text[len("search "):]
        webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
        speak("Opening search results.", voice)
    elif lower.startswith("write note "):
        with NOTES.open("a", encoding="utf-8") as file:
            file.write(text[len("write note "):] + "\n")
        speak("Note saved.", voice)
    elif lower == "read notes":
        speak(NOTES.read_text(encoding="utf-8") if NOTES.exists() else "No notes yet.", voice)
    elif lower == "help":
        speak("Try hello, time, date, open Google, open YouTube, search Wikipedia Python, search cats, write note study Python, read notes, or exit.", voice)
    else:
        speak("Sorry, I did not understand. Say help for commands.", voice)
    return True

def main():
    voice = input("Choose voice mode? (y/n): ").strip().lower() == "y"
    wishMe(voice)
    while handle_command(takeCommand(voice), voice):
        pass

if __name__ == "__main__":
    main()
