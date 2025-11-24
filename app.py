from flask import Flask, request, send_file, render_template
from gtts import gTTS
from io import BytesIO

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_tts():
    data = request.json
    text = data.get('text', '')
    lang = data.get('lang', 'en')
    voice_style = data.get('voice_style', 'normal')
    duration = int(data.get('duration', 1))  # 1,2,5,10,15 minutes

    if not text:
        return {"error": "Text is required"}, 400

    # Approximate speed to match target duration
    words = len(text.split())
    target_wpm = words / (duration * 60)  # words per second
    normal_wpm = 2.2  # approx 130 wpm in words/sec
    slow = target_wpm < normal_wpm

    # Adjust for voice style
    if voice_style in ['deep', 'angry']:
        slow = False
    elif voice_style in ['child', 'calm', 'sad']:
        slow = True

    tts = gTTS(text=text, lang=lang, slow=slow)
    mp3_fp = BytesIO()
    tts.write_to_fp(mp3_fp)
    mp3_fp.seek(0)

    return send_file(
        mp3_fp,
        mimetype="audio/mpeg",
        as_attachment=True,
        download_name="tts_output.mp3"
    )

if __name__ == "__main__":
    app.run(debug=True, port=5022)
