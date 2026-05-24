# IPL Reels Offline Studio 🏏🔥
> **100% Private, Local Offline Instagram Reels Generator & Native Voiceover Synthesizer**

An elite, state-of-the-art web application that generates, customizes, and previews cinematic **30-second Hinglish IPL Instagram Reels scripts** dynamically tailored to active cricket matches—all running **100% offline, privately, and locally** without requiring any 3rd-party API keys or internet connection.

The application is hard-locked to prioritize the ultimate climax scene of **Mumbai Indians vs Rajasthan Royals**, packed inside a gorgeous dark-neon glassmorphism UI, a scrolling broadcast live scoreboard marquee, and a fully functional **sequential audio player** with native browser-synthesized voiceover profiles.

---

## 🌟 Key Features

### 1. 💾 100% Private Local Script Compiler
- Instantly compiles custom **30-second Reels scripts** in raw structured JSON format in under **5 milliseconds**!
- Completely offline—no internet, no API tokens, and no server generation delays.
- Adapts to custom narration tones (Goosebumps, High-Energy, Desi Hype, Emotional), finish scenarios, commentary styles, and local scoreboard details.

### 2. 🎙️ Browser-Native Offline Voiceover Engine
- Leverages the browser-native **Web Speech API (`window.speechSynthesis`)** directly on the client side for zero-latency, lag-free audio playback.
- **Dynamic Speaker Profile Mapping:** Created unique voice parameter profiles (tuning pitch, speed, and accents) for all 8 premium studio voices:
  - **Fenrir:** Fast, high-energy stadium announcements.
  - **Aoede:** Slower, inspirational and emotional voiceover.
  - **Puck:** Higher pitch, energetic meme voiceover.
  - **Leda:** Lower pitch, slower storytelling rate for intense and dramatic storytelling vibes.
  - *And custom profiles for Kore, Charon, Orus, and Zephyr.*
- Standardizes standard accents (`Hinglish`, `Hindi`, and `English`) naturally based on locally available system voices.

### 3. 🏏 Broadcast Scoreboard Ticker
- A top scrolling marquee ticker displaying broadcast-grade live scoreboard updates for RR vs MI, RCB vs CSK, KKR vs SRH, and more, running entirely offline on the client browser.

### 4. 📻 Premium Audio Storyboard Player
- Upgraded sequential timeline player:
  - Triggers and manages local voice synthesis for each of the 6 timeline segments.
  - Runs a high-precision `setInterval` loop (50ms) tracking audio progress and updates progress bars, ticking timers, active card highlights, and large glowing subtitles in perfect synchronization.
  - **🔊 Individual Audios:** Play, pause, or repeat specific segments independently via audio speaker triggers directly on timeline card headers.

---

## ⚙️ Environment Configuration

Since the studio is completely self-contained and offline, **no third-party API keys are required**! The `.env` file can simply define the environment:
```env
ENVIRONMENT=development
```

---

## 🚀 How to Run Locally

### 1. Installation
Install standard python dependencies:
```bash
pip install -r requirements.txt
```

### 2. Start the Server
Run the Flask server:
```bash
python3 app.py
```

### 3. Open UI
Open your browser and navigate to:
**[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---

## 🐳 Containerization with Docker

The application containerizes beautifully with Docker and runs with zero external internet dependencies at runtime!

### 1. Build the Docker Image
```bash
docker build -t ipl-reels-studio .
```

### 2. Run the Docker Container
```bash
docker run -d -p 5000:5000 ipl-reels-studio
```
The application will be accessible at `http://localhost:5000`.

---

## 📁 Project Structure

- `app.py`: Clean Flask backend, server routes serving UI, and the dynamic local script compiler (`generate_reel_script_offline`).
- `index.html`: Immersive responsive SPA UI, dark-neon glassmorphism styles, browser-native SpeechSynthesis coordinator, and broadcast marquee.
- `requirements.txt`: Python package manager dependencies.
- `Dockerfile`: Multi-stage Docker configuration.
- `.env`: Environment variables.
- `walkthrough.md`: Technical summary and validation metrics.
# mivsrr
