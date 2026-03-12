from gtts import gTTS
import os

def text_to_speech(text: str, output_path: str = "static/audio/response.mp3") -> str:
    try:
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(output_path)
        print(f"Audio saved: {output_path}")
        return output_path
    except Exception as e:
        print(f"TTS Error: {str(e)}")
        return None