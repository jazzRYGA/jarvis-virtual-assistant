import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from google import genai
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()  
API_KEY = os.getenv("GOOGLE_API_KEY")

# Safety check
if not API_KEY:
    raise ValueError("❌ ERROR: API key not found. Add GOOGLE_API_KEY=your_key to .env")


# Initialize the Google client safely
client = genai.Client(api_key=API_KEY)

recognizer = sr.Recognizer()
conversation_history = []

def Speak(text):
    print(f"Jarvis: {text}") 
    engine = pyttsx3.init('sapi5')
    engine.say(text)
    engine.runAndWait()
    
def AI_process(command):
    
    global conversation_history
    
    # User's message to history
    conversation_history.append({"role": "user", "content": command})
    
    # Keep only last few exchanges to avoid overload
    if len(conversation_history) > 10:
        conversation_history = conversation_history[-6:]
    
    # Convert history into" conversation style prompt
    context = "\n".join(
         [f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history]
                       )    
    # Generating Jarvis Response --->>
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="You are Jarvis, Tony Stark’s AI assistant from the Iron Man universe. "
        "Speak in a calm, confident, and witty tone. Address the user as 'sir' or 'madam'. "
        "Be formal yet slightly humorous, offering short, intelligent replies. "
        "continue the conversation naturally based on prior context.\n\n"
        f"{context}\nJarvis:"
    )
    
    # Adding Jarvis's response to Memory
    conversation_history.append({"role": "jarvis", "content": response.text})
    
    return response.text
        

def processCommand(command):
    
    if "open google" in command.lower():
        Speak("Opening Google")
        webbrowser.open("https://google.com")
        
    elif "open facebook" in command.lower():
        Speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
        
    elif "open youtube" in command.lower():
        Speak("Opening YouTube")
        webbrowser.open("https://youtube.com") 
        
    elif "open linkedin" in command.lower():
        Speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com") 
        
    elif command.lower().startswith("play"):
        try: 
            song = command.lower().split(" ")[1]
            link = musicLibrary.music[song]
            Speak(f"Playing {song}")  
            webbrowser.open(link)
        except:
            Speak("Sorry sir, I could not find that song in your library.")      
    
    else:
        # let AI handle the Request
        output = AI_process(command)
        Speak(output)
       

if __name__ == "__main__":
    Speak("Initializing Jarvis...")
    jarvis_active = False # stays active after “Jarvis” is called
    last_active_time = 0

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)

            print("Recognizing...")
            word = recognizer.recognize_google(audio)
            print("You said:", word)

            if "goodbye" in word.lower() or "goodbye jarvis" in word.lower() or "shut down jarvis" in word.lower():
                Speak("Goodbye sir, shutting down completely.")
                exit()
                
            elif "jarvis" in word.lower():
                Speak("Yes Boss")
                jarvis_active = True # Jarvis stays awake
                last_active_time = time.time() # Update the last Active Time
                
            elif jarvis_active:  # if Jarvis is active, handle directly
                processCommand(word)
                last_active_time = time.time() # Update the Last Active Time
            
        except sr.WaitTimeoutError:  # Auto-sleep check
            # Check inactivity only if nothing heard
            if jarvis_active and (time.time() - last_active_time > 10):
                Speak("Going to sleep mode, sir.")
                jarvis_active = False
                       
        except sr.UnknownValueError:
                pass
        except sr.RequestError as e:
                print("⚠️ Could not request results from Google Speech Recognition service:", e)
        except Exception as e:
                print("Error:", e)

   