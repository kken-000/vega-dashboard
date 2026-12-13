from flask import Flask, render_template, jsonify, send_from_directory, Response
import urllib.request
import json
import datetime
import os
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC

app = Flask(__name__)
MUSIC_DIR = "/root/dashboard/static/music"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def data():
    pht = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)
    time_str = pht.strftime("%H:%M")
    date_str = pht.strftime("%A, %B %d")

    weather_text, temp = "Clear", "--"
    try:
        req = urllib.request.Request("https://wttr.in/Manila?format=j1", headers={'User-Agent': 'curl/7.68.0'})
        with urllib.request.urlopen(req, timeout=3) as response:
            w_data = json.loads(response.read().decode())
            current = w_data['current_condition'][0]
            temp = current['temp_C']
            weather_text = current['weatherDesc'][0]['value']
    except: pass

    return jsonify({"time": time_str, "date": date_str, "temp": temp, "weather": weather_text})

@app.route('/api/music')
def get_music():
    try:
        files = [f for f in os.listdir(MUSIC_DIR) if f.endswith('.mp3')]
        clean_files = []
        for f in files:
            display_name = f.split('[')[0].strip()
            if not display_name:
                display_name = f.replace('.mp3', '')
            clean_files.append({"file": f, "name": display_name})
        return jsonify(clean_files)
    except Exception as e:
        return jsonify([])

@app.route('/static/music/<path:filename>')
def stream_music(filename):
    return send_from_directory(MUSIC_DIR, filename)

# New Route: Extract Album Art
@app.route('/api/albumart/<path:filename>')
def get_album_art(filename):
    filepath = os.path.join(MUSIC_DIR, filename)
    try:
        audio = ID3(filepath)
        for tag in audio.values():
            if isinstance(tag, APIC):
                return Response(tag.data, mimetype=tag.mime)
    except Exception as e:
        pass
    return Response(status=404)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
