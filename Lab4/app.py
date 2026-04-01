from flask import Flask, render_template, request, send_file
from gtts import gTTS
import os
import uuid

app = Flask(__name__)

# Створюємо папку для тимчасових аудіофайлів
if not os.path.exists('static/audio'):
    os.makedirs('static/audio')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize():
    text = request.form.get('text')
    lang = request.form.get('lang', 'uk') # За замовчуванням українська

    if not text:
        return "Будь ласка, введіть текст", 400

    # Генерація унікального імені файлу
    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join('static/audio', filename)

    # Використання gTTS API
    tts = gTTS(text=text, lang=lang)
    tts.save(filepath)

    return {"audio_url": f"/static/audio/{filename}"}

if __name__ == '__main__':
    app.run(debug=True)