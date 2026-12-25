import sys, os
from pathlib import Path
# from unittest.mock import Mock, patch
lazy import unittest
lazy import json

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lms_api_wrapper import Choice, Client, Decision, Noul, Score, ModelType

from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("LM_TOKEN")


client = Client(api_key=api_key, default_model="d1-omni-600m", context_length=1000)

class TestDecisions(unittest.TestCase):
    def testListModel(self):
        self.assertIsNotNone(client.list_models_of_type(ModelType.DECISION))
        self.assertIsInstance([el["key"] for el in client.list_models_of_type(Client.ModelType.DECISION)], list)
        print("Available Models: ", [el["key"] for el in client.list_models_of_type(Client.ModelType.DECISION)])
    def testDecision(self):        
        q1 = Choice("route", "Which team should handle this?", {"billing": None, "shipping": None, "technical": None})
        q2 = Noul("angry", "Is the customer angry?")
        q3 = Score("urgency", "How urgent is this?", ["can wait", "this week", "today", "right now"])

        d = Decision(client=client, state="Customer message: I was charged twice for my order last week and nobody has replied. ")

        r = d.decide(q1, q2, q3)
        
        self.assertIsInstance(r["model"], str)
        self.assertIsInstance(r["answers"]["route"]["choice"], str)
        self.assertIsInstance(r["answers"]["route"]["probabilities"]["billing"], float)
        self.assertIsInstance(r["answers"]["angry"]["noul"], float)
        self.assertIsInstance(r["answers"]["urgency"]["confidence"], float)
        self.assertIsInstance(r["usage"]["input_tokens"], int)

        print(json.dumps(r, indent=2))
        
if __name__ == "__main__":
    unittest.main()
