# Jarvis – AI Virtual Assistant (Python)

A smart, voice-controlled virtual assistant inspired by **Jarvis from Iron Man**, built using Python, Speech Recognition, pyttsx3, and Google Gemini AI (gemini-2.5-flash).  
Jarvis can open websites, play music, remember context, respond intelligently, and follow wake-word activation.

---

## Features

### Voice Recognition
- Wake word activation: **“Jarvis”**
- Auto-sleep after inactivity
- Uses `SpeechRecognition` for accurate speech input

### Text-to-Speech
- Smooth responses using `pyttsx3` with Windows SAPI5

### AI-Powered Conversation
- Uses Google Gemini (`google-genai`)
- Maintains short conversation memory
- Speaks naturally in Jarvis style (like in IRON-MAN Universe)

### System Commands (flexible)
Jarvis can instantly open:
- Google  
- YouTube  
- Facebook  
- LinkedIn  

### Music System (Code-Word Based)
To avoid mis-hearing long song names, each song has a short trigger:
alpha → Shape of You
beta → Believer
gamma → Heat Waves

You can say:
"play alpha"
"please play beta"
"jarvis play gamma song"

Jarvis detects the code word anywhere in the sentence and plays the correct song.

### Music Playback Method
All songs are played via **YouTube links** in `musicLibrary.py`.

---

## Why `playsound` Is Not Included
This project **does not play local MP3 files** — only online links.

`playsound` was removed because:
- It is **broken on Python 3.12+ and 3.13**
- Causes installation errors
- Not needed for YouTube playback

### ✔ If someone wants local audio playback, they can install:
pip install pygame
pip install simpleaudio
pip install pydub

## 📁 Folder Structure

project_3_jarvis/
│── main.py
│── client.py
│── musicLibrary.py
│── test_1.py
│── test_2.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env (NOT uploaded to GitHub)
│── .venv/ (ignored)
│── pycache/ (ignored)

## Installation

1. Clone the repo:
```bash
   git clone https://github.com/yourusername/project_3_jarvis.git
   cd project_3_jarvis

2. Create virtual environment (Python 3.10)
   py -3.10 -m venv .venv
3. Activate it:
   .venv\Scripts\activate
4. Install dependencies:
   pip install -r requirements.txt 

▶️ How to Run
python main.py
Wake word: Jarvis

Example commands:

"open google"

"open youtube"

"play alpha"

"who is albert einstein"

"goodbye jarvis"

🧠 Tech Stack
Python 3.10

SpeechRecognition

PyAudio

pyttsx3

google-genai

python-dotenv

🔒 Security
.env is ignored (no API keys uploaded)

.venv is ignored

Cache files ignored

Clean, safe, professional GitHub repository

🙌 Credits
Jarvis Assistant created by Lokamanya (Jazz)
Powered by Google Gemini AI
Inspired by Marvel’s Jarvis ( Not that Advance but in later versions it will be....)



