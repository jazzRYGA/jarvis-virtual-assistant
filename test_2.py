import speech_recognition as sr
import pyttsx3
import time

recognizer = sr.Recognizer()

def Speak(text):
    print(f"🗣️ Speaking: {text}")
    engine = pyttsx3.init('sapi5')  # new instance every call
    engine.say(text)
    engine.runAndWait()
    engine.stop()  # fully release driver

if __name__ == "__main__":
    Speak("Initializing Jarvis...")

    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)

            print("Recognizing...")
            word = recognizer.recognize_google(audio)
            print(f"You said: {repr(word)}")

            print("Inside loop: about to say Yes Boss")
            Speak("Yes Boss")
            time.sleep(0.5)

        except sr.WaitTimeoutError:
            print("⏳ No speech detected (timeout).")
        except sr.UnknownValueError:
            print("🤔 Could not understand audio.")
        except sr.RequestError as e:
            print("⚠️ Could not request results from Google Speech Recognition service:", e)
        except Exception as e:
            print("⚠️ Unexpected error:", repr(e))
