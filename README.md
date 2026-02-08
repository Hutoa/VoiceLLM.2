VoiceLLM Minimal Prototype

Overview

This is a minimal Python prototype for a voice-enabled chat/home-assistant with a plugin architecture. It provides:

- A simple `Assistant` core that calls OpenAI (optional) or echoes text.
- A FastAPI HTTP API to send messages and list plugins.
- Plugin interface and two sample plugins: weather (using OpenWeatherMap) and heating (stub).

Goals

- Provide a scaffold you can extend with STT/TTS and device integrations.

Quick setup (Windows)

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Set environment variables (optional for richer behavior)

- `OPENAI_API_KEY` — to enable OpenAI chat responses
- `OPENWEATHER_API_KEY` — for the weather plugin

You can set them in PowerShell like:

```powershell
$env:OPENAI_API_KEY = "sk-..."
$env:OPENWEATHER_API_KEY = "your_openweather_key"
```

4. Run the server

```powershell
python run.py
```

5. Example API usage

Send a message:

```powershell
curl -X POST "http://127.0.0.1:8000/message" -H "Content-Type: application/json" -d '{"text":"What's the weather?"}'
```

List plugins:

```powershell
curl "http://127.0.0.1:8000/plugins"
```

Next steps / Notes

- Add STT/TTS: integrate libraries like `vosk`, `sounddevice`, `pyttsx3`, or cloud STT/TTS APIs.
- Add connectors: implement plugin classes to communicate with your heating system, lighting, Steam, etc.
- For device control, prefer authenticated, secure interfaces (local network APIs, MQTT, or vendor SDKs).

