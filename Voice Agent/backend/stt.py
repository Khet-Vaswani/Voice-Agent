import speech_recognition as sr

def transcribe_audio(audio_path: str) -> str:
    recognizer = sr.Recognizer()
    
    with sr.AudioFile(audio_path) as source:
        audio = recognizer.record(source)
    
    try:
        text = recognizer.recognize_google(audio)
        print(f"Transcribed: {text}")
        return text
    except sr.UnknownValueError:
        return "Sorry, I could not understand the audio"
    except sr.RequestError:
        return "Sorry, speech recognition service is unavailable"