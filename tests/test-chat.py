import sys, os
from pathlib import Path
import unittest
from time import sleep

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


from lms_api_wrapper import *

from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("LM_TOKEN")

client = Client(api_key=api_key, default_model="qwen3.5-4b", context_length=8000)
client_decisions = Client(api_key=api_key, default_model="d1-omni-600m")

chat = Chat(client, system_prompt="Schreibe ohne markdown formatierungen.")

class TestChat(unittest.TestCase):
    def test_list_models(self):
        l = [el["key"] for el in client.list_models_of_type(Client.ModelType.LLM)]
        
        self.assertIsNotNone(l)
        self.assertIsInstance(l, list)
        
        print(l)
    
    def test_responses(self):

        r = chat.chat("Wie viele Bundesländer hat Deutschland?", pReasoning_effort=ReasoningEffort.OFF)
        self.assertIsNotNone(r)
        r = Chat.response_to_str(r)
        self.assertIsInstance(r, str)
            
    def test_response_for_truth(self):
        r = chat.chat("Wie viele Bundesländer hat Deutschland?", pReasoning_effort=ReasoningEffort.OFF)
        self.assertIsNotNone(r)
        
        q = Noul(name="wahr", question="Ist diese Aussage richtig?", true="Dort steht, dass Deutschland 16 Bundesländer hat", false="Dort wird nicht genannt, dass Deutschland 16 Bundesländer hat.")
        dec = Decision(client_decisions, state=f"Aussage: {Chat.response_to_str(r)}")
        
        res = dec.decide(q)
        self.assertGreaterEqual(res["answers"]["wahr"]["noul"], 0.5)
        
        
        
        
        
        
if __name__ == "__main__":
    unittest.main()

    