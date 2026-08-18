import datetime
import os
import webbrowser

import pyttsx3
import speech_recognition as sr


# -----------------------------
# Text-to-Speech setup
# -----------------------------

engine = pyttsx3.init()
engine.setProperty("rate", 175)


def speak(text):
    """Speak and display Jarvis' response."""
    print(f"Jarvis: {text}")

    try:
        engine.stop()
        engine.say(text)
        engine.runAndWait()
    except Exception as error:
        print(f"TTS error: {error}")


# -----------------------------
# Voice input
# -----------------------------

def listen():
    """Listen for a voice command."""
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )
        except sr.WaitTimeoutError:
            return ""

    try:
        command = recognizer.recognize_google(audio)
        print(f"You: {command}")
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""


# -----------------------------
# Text input
# -----------------------------

def text_command():
    """Get a command from the keyboard."""
    command = input("You: ")
    return command.lower().strip()


# -----------------------------
# Command handling
# -----------------------------

def handle_command(command):

    if not command:
        return True

    # Exit
    if command in ["exit", "quit", "goodbye", "stop"]:
        speak("Goodbye, sir.")
        return False

    # Time
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}.")

    # Date
    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {current_date}.")

    # Open YouTube
    elif "open youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    # Open Google
    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    # Open ChatGPT
    elif "open chatgpt" in command:
        speak("Opening ChatGPT.")
        webbrowser.open("https://chatgpt.com")

    # Search Google
    elif command.startswith("search "):
        query = command.replace("search ", "", 1)
        speak(f"Searching Google for {query}.")
        webbrowser.open(
            "https://www.google.com/search?q="
            + query.replace(" ", "+")
        )

    # Open Notepad
    elif "open notepad" in command:
        speak("Opening Notepad.")
        os.system("notepad.exe")

    # Open Calculator
    elif "open calculator" in command:
        speak("Opening Calculator.")
        os.system("calc.exe")

    # Greeting
    elif "hello" in command or "hi jarvis" in command:
        speak("Hello. How can I help you?")

    else:
        speak(
            "I don't know that command yet. "
            "Try asking me to open a website, search Google, "
            "open an application, or tell you the time."
        )

    return True


# -----------------------------
# Main program
# -----------------------------

def main():

    print("=" * 50)
    print("              JARVIS")
    print("       Python Desktop Assistant")
    print("=" * 50)

    speak("Jarvis online. How can I help you?")

    while True:

        print("\nChoose input mode:")
        print("1. Voice")
        print("2. Text")
        print("3. Exit")

        choice = input("Mode: ").strip()

        if choice == "1":
            command = listen()

        elif choice == "2":
            command = text_command()

        elif choice == "3":
            speak("Goodbye, sir.")
            break

        else:
            print("Invalid option.")
            continue

        if not handle_command(command):
            break


if __name__ == "__main__":
    main()