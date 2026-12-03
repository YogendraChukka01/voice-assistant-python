"""Voice Assistant for Desktop Automation.

Project: Voice Assistant for Desktop Automation
Author: Yogendra Chukka
Version: 1.0.0
Description: A Python-based desktop voice assistant for speech recognition,
text-to-speech, browser automation, and keyboard automation.
Year: 2024
"""

import ctypes
import datetime
import os
import subprocess
import webbrowser
from ctypes import wintypes
from pathlib import Path
from time import monotonic, sleep

import pyautogui
import pyttsx3
import pywhatkit
import speech_recognition as sr

engine = pyttsx3.init()


def speak(text):
    """Speak the provided text."""
    engine.say(text)
    engine.runAndWait()


def listen():
    """Listen for user speech and return recognized text."""
    recognizer = sr.Recognizer()
    recognizer.operation_timeout = 10
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=12)
    except sr.WaitTimeoutError:
        return None

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print("User said:", query)
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        query = None
    except sr.RequestError as e:
        print("Sorry, could not request results; {0}".format(e))
        query = None

    return query


def wish():
    """Greet the user according to the current time."""
    hour = datetime.datetime.now().hour
    current_time = datetime.datetime.now().strftime("%I:%M %p")

    if hour < 12:
        greeting = "GOOD MORNING SIR, I AM SREE YOUR VIRTUAL ASSISTANT"
    elif hour < 15:
        greeting = "GOOD AFTERNOON SIR, I AM SREE YOUR VIRTUAL ASSISTANT"
    elif hour < 18:
        greeting = "GOOD EVENING SIR, I AM SREE YOUR VIRTUAL ASSISTANT"
    else:
        greeting = "HELLO SIR, I AM YOUR SREE YOUR VIRTUAL ASSISTANT"

    speak(greeting)
    print(greeting)
    speak(f"sir current time is {current_time}")


def open_website(query):
    """Open a website based on the recognized query text."""
    target = query.replace("website", "").strip()
    if not target:
        return

    speak(f"opening {target} sir")
    print(f"opening {target} sir")
    webbrowser.open(f"https://www.{target}.com")
    sleep(0.5)


def open_youtube():
    """Open YouTube in the default browser."""
    speak("opening youtube sir")
    print("opening youtube sir")
    webbrowser.open("https://www.youtube.com")
    sleep(0.5)


def foreground_window():
    """Read the active window handle and owning process on Windows."""
    user32 = ctypes.windll.user32
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    window = user32.GetForegroundWindow()
    pid = wintypes.DWORD()
    if window:
        user32.GetWindowThreadProcessId(window, ctypes.byref(pid))
    return window, pid.value


def type_in_notepad():
    """Dictate only while the Notepad window we opened stays in focus."""
    if os.name != "nt":
        speak("Notepad dictation is only available on Windows.")
        return

    print("Opening Notepad for dictation.")
    try:
        system_root = Path(os.environ.get("SystemRoot", "C:/Windows"))
        process = subprocess.Popen([str(system_root / "System32" / "notepad.exe")])
    except OSError as exc:
        print("Notepad could not be opened:", exc)
        speak("I could not open Notepad.")
        return

    until = monotonic() + 5
    target = None
    while monotonic() < until:
        window, pid = foreground_window()
        if window and pid == process.pid:
            target = window
            break
        sleep(0.1)
    if not target:
        speak("I could not verify the Notepad window, so I will not type.")
        return

    missed = 0
    while missed < 3:
        if foreground_window() != (target, process.pid):
            speak("Notepad lost focus. Dictation stopped.")
            return
        text = listen()
        if not text:
            missed += 1
            continue
        missed = 0
        command = text.strip().lower()
        if command in {"stop writing", "exit"}:
            speak("Dictation stopped. Save your text in Notepad.")
            return
        if foreground_window() != (target, process.pid):
            speak("Notepad lost focus. Dictation stopped.")
            return
        if command == "save":
            pyautogui.hotkey("ctrl", "s")
            speak("Finish saving in Notepad. Dictation stopped.")
            return
        pyautogui.write(text)
    speak("No speech detected. Dictation stopped.")


def main():
    """Run the voice assistant main loop."""
    speak("Welcome I am sree your virtual assistant sir")
    print("Welcome I am sree your virtual assistant sir")
    wish()
    speak("I am sree your Virtual Assistant sir")
    sleep(0.5)

    while True:
        query = listen()
        if not query:
            continue

        query = query.lower()
        if query.strip() in {"exit", "quit"}:
            break
        if "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"sir current time is {current_time}")
            print(f"sir current time is {current_time}")
            sleep(0.5)
        elif "youtube" in query:
            open_youtube()
        elif "website" in query:
            open_website(query)
        elif "type" in query:
            type_in_notepad()
        else:
            speak("sir something problem sir")


if __name__ == "__main__":
    main()
