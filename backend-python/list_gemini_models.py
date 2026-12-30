
from google import genai
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

print("Models available to your API key:\n")

for model in client.models.list():
    actions = getattr(model, "supported_actions", []) or []

    if "generateContent" in actions:
        print(f"Name: {model.name}")
        print(f"Supported actions: {actions}")
        print("-" * 50)

client.close()
