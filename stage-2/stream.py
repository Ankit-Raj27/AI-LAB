import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(http_options={"retry_options": {"attempts": 1}})
MODEL = "gemini-3.5-flash-lite"
start = time.time()
first = None
full = ""

reply = client.interactions.create(
    model=MODEL,
    input="Explain what a database index is in about 150 words.",
    generation_config={"thinking_level": "low"},
    stream=True,
)

for event in reply:
    if event.event_type == "step.delta" and event.delta.type == "text":
        piece = event.delta.text
        if first == None:
            first = time.time() - start
        full += piece
        print(piece, end="", flush=True)
print()
print(round(first, 2))
print(round(time.time() - start, 2))
