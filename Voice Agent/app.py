from flask import Flask, render_template, request, jsonify
from backend.stt import transcribe_audio
from backend.llm import get_response
from backend.tts import text_to_speech
from dotenv import load_dotenv
import os
import uuid

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    try:
        # Audio file receive karo
        audio_file = request.files['audio']
        
        # Unique filename banao
        filename = f"static/audio/input_{uuid.uuid4().hex}.wav"
        audio_file.save(filename)
        
        # Speech to Text
        user_text = transcribe_audio(filename)
        
        # Gemini se response lo
        ai_response = get_response(user_text)
        
        # Text to Speech
        output_audio = f"static/audio/response_{uuid.uuid4().hex}.mp3"
        text_to_speech(ai_response, output_audio)
        
        # Cleanup input file
        os.remove(filename)
        
        return jsonify({
            'success': True,
            'user_text': user_text,
            'ai_response': ai_response,
            'audio_url': f"/{output_audio}"
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=False, use_reloader=False)