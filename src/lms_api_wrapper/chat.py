import requests
import enum
import json

from . import Client




class Chat:
    def __init__(self, client:Client, system_prompt:str|None=None, model:str|None=None, stream:bool=False, store:bool=True, repeat_penalty:int=None):
        self.client:Client = client
        self.repeat_penalty = repeat_penalty
        # self.stream = stream
        self.store = store
        
        self.previous_id:str = "unset"
        
        
        self.system_prompt = system_prompt
        if system_prompt == None: self.system_prompt = ""
        
        if model == None:
            self.model:str = self.client.default_model
        else:
            self.model:str = model
            
    def _prepare_request_body(self, pInput:str, pMax_tokens:int, pReasoning_effort:str, pStream_answer:bool):
        request_body = {
            "model": self.model,
            "input": pInput,
            "system_prompt": self.system_prompt,
            "stream": pStream_answer,
            "store": self.store
        }
        
        if self.previous_id != "unset": request_body["previous_response_id"] = self.previous_id
        if self.repeat_penalty != None: request_body["repeat_penalty"] = self.repeat_penalty
        
        if pMax_tokens > 0: request_body["max_output_tokens"] = pMax_tokens
        if pReasoning_effort != None: request_body["reasoning"] = pReasoning_effort
        
        return request_body
            
    def chat(self, pInput:str, pMax_tokens:int=-1, pReasoning_effort:str=None):
        
        request_body = self._prepare_request_body(pInput=pInput, pMax_tokens=pMax_tokens, pReasoning_effort=pReasoning_effort, pStream_answer=False)
        
        
        r = requests.post(self.client.api_url + "chat", json=request_body, headers=self.client.api_headers, stream=False)
        

        if r.status_code == 200:
            self.previous_id = r.json()["response_id"]            
            return r.json()
        else: 
            return r.json()

    
    def stream(self, pInput:str, pEvent_handlers:dict[str, callable], pMax_tokens:int=-1, pReasoning_effort:str=None):
        
        request_body = self._prepare_request_body(pInput=pInput, pMax_tokens=pMax_tokens, pReasoning_effort=pReasoning_effort, pStream_answer=True)

        r = requests.post(self.client.api_url + "chat", json=request_body, headers=self.client.api_headers, stream=True)
        
        event_type = ""
        messages = []

        for line in r.iter_lines():
            if line:
                line_content = line.decode("utf-8")
                if line_content.startswith("event"):
                    line_content = line_content.split(" ")[1]
                    event_type = line_content
                else:
                    line_content = json.loads(line_content.removeprefix("data: "))
                    event_type = line_content["type"]
                    if event_type in pEvent_handlers.keys():
                        try:
                            pEvent_handlers[event_type](line_content)
                        except TypeError:
                            raise TypeError(f"The passed handler for {event_type} is not a callable function!")
                    
                    if event_type == "chat.end":
                        return line_content["result"]     
                        
    @staticmethod
    def response_to_str(response:dict):
        if "error" not in response.keys():
            return ("\n".join([el["content"] for el in response["output"] if el["type"] == "message"]))
        else:
            return(response["error"]["message"])
    
    
class ReasoningEffort(enum.StrEnum):
    OFF = "off"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    ON = "on"
    
    
        
