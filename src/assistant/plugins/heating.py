from ..core import PluginBase


class HeatingPlugin(PluginBase):
    name = "heating"

    def handle(self, text: str, context: dict):
        lowered = text.lower()
        if "heat" in lowered or "heating" in lowered or "thermostat" in lowered:
            # This is a stub. Replace with real integration (MQTT, HTTP, vendor SDK, etc.)
            if "on" in lowered or "turn on" in lowered:
                return {"handled": True, "response": "Turning heating on (stub)."}
            if "off" in lowered or "turn off" in lowered:
                return {"handled": True, "response": "Turning heating off (stub)."}
            return {"handled": True, "response": "Heating plugin received the command (stub)."}
        return {"handled": False}
