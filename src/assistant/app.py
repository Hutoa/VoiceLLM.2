from fastapi import FastAPI
from pydantic import BaseModel
from .core import Assistant
from .plugins import WeatherPlugin, HeatingPlugin

app = FastAPI(title="VoiceLLM Prototype")
assistant = Assistant()
assistant.register_plugin(WeatherPlugin())
assistant.register_plugin(HeatingPlugin())


class MessageIn(BaseModel):
    text: str


@app.post("/message")
def message(msg: MessageIn):
    resp = assistant.handle_text(msg.text)
    return {"response": resp}


@app.get("/plugins")
def list_plugins():
    return {"plugins": [p.name for p in assistant.plugins]}
