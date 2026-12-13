# Liquid Glass Dashboard

A local web-based dashboard built with Python (Flask) and HTML/CSS/JS. Runs inside a Debian Proot environment on an Android phone.

## Features
- Live Clock & Date (Philippine Time)
- Weather Fetching (wttr.in API)
- Local Music Player
- Dynamic Album Art & Color Extraction (ColorThief)
- Web Audio API Visualizer

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Add your music: Create a `static/music/` folder and put your `.mp3` files there.
3. Add a background: Put a `bg.jpg` inside a `static/` folder.
4. Run: `python3 app.py`
5. Open `http://localhost:5000`
