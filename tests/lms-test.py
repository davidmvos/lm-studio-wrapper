lazy import os
lazy import sys
from pathlib import Path
from dotenv import load_dotenv
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lms_api_wrapper import *
load_dotenv()
api_key = os.getenv("LM_TOKEN")


client = Client(api_key=api_key, default_model="d1-omni-600m", context_length=1000)

#print([el["key"] for el in client.list_models_of_type(Client.ModelType.LLM)])

# print(client.list_models_of_type(ModelType.LLM))


x = client.load_default_model()
print(x)

client.unload_default_model()
