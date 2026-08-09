<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=flat"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat"/>
  <img src="https://img.shields.io/badge/release-v1.0.0-blue?style=flat"/>
</p>

# Voice Assistant (Python)

> A voice-controlled desktop assistant named **SREE** — speech recognition, text-to-speech, browser automation, and Notepad dictation in a single Python file.

> **Historical project note:** This repository preserves an early Python project created during 12th standard. The source is kept intentionally close to its original implementation to document the learning journey. Only sensitive values (passwords, personal data) have been removed.

---

## Project Snapshot

```
┌──────────────────────────────────────────────────────┐
│ 🎙️ SREE — Voice Assistant                            │
│                                                      │
│ Voice-controlled desktop automation                  │
│                                                      │
│ AI        Full Stack       Tools                      │
│ Python    SpeechRec       pyautogui  pywhatkit   │
│ 3.8+      pyttsx3         webbrowser                 │
│                                                      │
│ Status: Educational (v1.0.0)  License: MIT           │
└──────────────────────────────────────────────────────┘
```

---

## The Problem

Controlling a computer hands-free — opening websites, dictating text, checking the time — requires either expensive commercial software or learning complex voice-command frameworks. A simple, self-contained assistant that works out of the box lowers the barrier to exploring voice automation.

```
PROBLEM

Desktop tasks (browsing, dictation, time)
require manual input or premium tools.

        ↓

SOLUTION

A single Python script that listens
to voice commands and automates the
desktop via browser, TTS, and keyboard emulation.
```

---

## How It Works

```
INPUT
  ↓           Microphone
  ↓
RECOGNITION   SpeechRecognition (Google Web API)
  ↓           Converts speech → text
ROUTING       Keyword matching on recognized text:
  ↓           "time" | "youtube" | "website" | "type"
HANDLERS      time → speak current time
  ↓           youtube → webbrowser.open(youtube.com)
  ↓           website → webbrowser.open(target.com)
  ↓           type → os.startfile(Notepad) → pyautogui.write()
OUTPUT        pyttsx3 text-to-speech responses
  ↓
LOOP          Waits for next command
```

### Notepad Dictation Flow

```mermaid
flowchart TD
    Start["User says: type"] --> OpenNP["Open Notepad<br/>os.startfile()"]
    OpenNP --> Listen["Listen for dictation<br/>speech_recognition"]
    Listen --> HasText{"Got text?"}
    HasText -->|No| Listen
    HasText -->|Yes| Write["pyautogui.write(text)"]
    Write --> Loop["Listen for command..."]
    Loop --> Cmd{"Command?"}
    Cmd -->|"save"| Save["Ctrl+S + enter filename"]
    Cmd -->|"copy"| Copy["Ctrl+A → Ctrl+C"]
    Cmd -->|"paste"| Paste["Ctrl+V"]
    Cmd -->|"clear"| Clear["Ctrl+A → Backspace"]
    Cmd -->|"exit"| Exit["Exit dictation mode"]
    
    style Start fill:#79c0ff,color:#0d1117
    style OpenNP fill:#0d1117,color:#79c0ff
    style Save fill:#7c3aed,color:#ffffff
    style Copy fill:#7c3aed,color:#ffffff
    style Paste fill:#7c3aed,color:#ffffff
```

---

## Features

- Speech recognition via microphone (Google Web Speech API)
- Text-to-speech responses with time-of-day greetings
- Voice-controlled YouTube and website opening
- Notepad dictation with pyautogui typing
- In-Notepad voice commands: save, copy, paste, clear, create
- Password-protected launch

---

## Tech Stack

### Core
Python 3.8+ · Single-file architecture (`sree_assistant.py`)

### Libraries
`speech_recognition` · `pyttsx3` (TTS) · `pyautogui` (keyboard/mouse) · `pywhatkit` · `webbrowser` (stdlib)

### Platform
Windows (Notepad integration via `os.startfile`)

---

## Engineering Decisions

### Why a single file?
This was an early project focused on learning — a single file keeps the entire flow visible and easy to trace. Every function from `listen()` to `type_in_notepad()` is just a few scroll-wheels away.

### Why Google Speech Recognition?
At the time, the `speech_recognition` library's Google Web API offered the easiest path to working speech-to-text without API keys or local model downloads. It requires internet access but has zero setup cost.

### Why pyttsx3 for TTS?
Offline text-to-speech with no API keys. Uses the OS's built-in speech engine (SAPI5 on Windows).

### Why pyautogui for Notepad?
Direct keyboard and mouse emulation — the simplest way to type into any application without complex UI automation frameworks.

---

## Getting Started

```bash
git clone https://github.com/YogendraChukka01/voice-assistant-python.git
cd voice-assistant-python
pip install -r requirements.txt
python sree_assistant.py
```

Enter the password when prompted, then speak commands like:
- "what time is it"
- "open youtube"
- "open website google"
- "type" (enters Notepad dictation mode)

---

## Project Structure

```
voice-assistant-python/
├── sree_assistant.py         # Main assistant script (single file)
├── requirements.txt          # Python dependencies
├── LICENSE                   # MIT license
└── README.md                 # This file
```

---

## Roadmap

- Add cross-platform support beyond Windows
- Improve command matching with natural language parsing
- Add a user-friendly GUI configuration panel
- Support for more desktop automation commands

---

<h3 align="center">

```
Built by Yogi

  Build.  Learn.  Ship.  Iterate.
```

</h3>
