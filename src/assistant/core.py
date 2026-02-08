import os
import requests
from typing import Any, Dict, List

try:
    import openai
except Exception:
    openai = None


class PluginBase:
    name: str

    def handle(self, text: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Return a dict with keys: handled(bool), response(str)"""
        return {"handled": False}


class Assistant:
    def __init__(self):
        self.plugins: List[PluginBase] = []
        self.openai_key = os.getenv("OPENAI_API_KEY")
        if openai and self.openai_key:
            openai.api_key = self.openai_key

    def register_plugin(self, plugin: PluginBase):
        self.plugins.append(plugin)

    def _try_plugins(self, text: str) -> Dict[str, Any]:
        context = {}
        for p in self.plugins:
            try:
                res = p.handle(text, context)
                if isinstance(res, dict) and res.get("handled"):
                    return res
            except Exception as e:
                # plugin errors shouldn't crash the assistant
                continue
        return {"handled": False}

    def handle_text(self, text: str) -> str:
        # Let plugins try to handle the text first
        plugin_res = self._try_plugins(text)
        if plugin_res.get("handled"):
            return plugin_res.get("response", "")

        # Fallback: use OpenAI if configured
        if openai and self.openai_key:
            try:
                resp = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": text}],
                    max_tokens=500,
                )
                return resp["choices"][0]["message"]["content"].strip()
            except Exception as e:
                return f"(openai error) {e}"

        # Final fallback: echo
        return f"You said: {text}"
