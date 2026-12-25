import sys, os
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


from lms_api_wrapper import *

from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("LM_TOKEN")

client = Client(api_key=api_key, default_model="qwen3.5-4b", context_length=8000)

print([el["key"] for el in client.list_models_of_type(Client.ModelType.LLM)])

chat = Chat(client)

def print_delta(delta):
    print(delta["content"], end="", sep="")
    
def print_empty(msg):
    print("\n\n\n\n")

events = {
    StreamEvent.MESSAGE.DELTA: print_delta,
    StreamEvent.REASONING.DELTA: print_delta,
    StreamEvent.REASONING.END: print_empty,
    StreamEvent.MESSAGE.END: print_empty
}


# r = chat.stream("Wie funktioniert das MCP protokoll genau?", pEvent_handlers=events, pReasoningEffort=ReasoningEffort.ON, pMax_tokens=5000)
r = chat.stream("Bitte schreibe eine kurze Stadtgeschichte zu Köln", pEvent_handlers=events, pReasoning_effort=ReasoningEffort.OFF, pMax_tokens=5000)

r = Chat.response_to_str(r)
print(r)