
import requests
import enum


class Client:
    def __init__(self, api_url:str="http://127.0.0.1:1234" + "/api/v1/", api_key:str|None=None, default_model:str|None=None, context_length:int|None=None):
        """A client representing a connection to LM Studios web server.
        
        :param str api_url: Base URL of the API (defaults to localhost port 1234)
        :param str api_key: (Optional) API key to use (if set to None no API key will be used)
        :param str default_model: (Optional) Name of the default model (can be changed with `set_model`)
        :param int context_length: (Optional) Context length that will be used when loading the default model (can be changed with `set_context_length`)
        """
        
        self.api_url = api_url.rstrip("/") +  "/" 
        self.decision_api_url = self.api_url.removesuffix("/api/v1/") + "/v1/"
        self.api_key = api_key
        self.default_model = default_model
        self.context_length = context_length
        
        self.default_model_instance_id = None
        
        if self.api_key != None:
            self.api_headers = {"Authorization": "Bearer " + self.api_key}
        else:
            self.api_headers = {}
    
    def list_models(self) -> list[dict]:
        """ Lists all downloaded models
        
        :returns list[dict]: List of the dowloaded models
        """
        r = requests.get(self.api_url+"models/", headers=self.api_headers)
        if r.status_code == 200:
            return r.json()["models"]
    
    def set_model(self, model:str) -> None:
        """Set the key of the default model.
        
        Note that this won't actually load the model nor change the currently loaded model.
        
        :param str model: The models key
        """
        
        self.default_model = model
    
    def set_context_length(self, context_length:int) -> None:
        """Set the context length of the model. Note that this won't change the context length of the model if it was already loaded."""
        
        self.context_length = context_length
        
        
    def list_loaded_models(self) -> list[str]:
        """ Gets the names of the currently loaded models
        
        :returns list[str]: List with the model keys of the models that are currently loaded 
        """
        return [el["id"] for el in self.list_loaded_models_full()]
    
    def list_loaded_models_full(self) -> list[dict[str, object]]:
        """Gets the full information of the currently loaded models
        
        :returns list[dict[str, object]]: List containing the models as an object
        """
        models = self.list_models()
        out =  []
        for element in models:
            if len(element["loaded_instances"]) > 0:
                for el in element["loaded_instances"]:
                    out.append(el)
        return out
    
    class ModelType(enum.StrEnum):
        LLM = "llm"
        DECISION = "decision"
        EMBEDDING = "embedding"
    
    def list_models_of_type(self, model_type:str) -> list[dict[str, object]]:
        """List all downloaded models, filtered by type. 
        
        :params str | ModelType model_type: The type of the model. Use the helper enum class `ModelType`.
        :returns list[dict[str, object]]:
        """
        models = self.list_models()
        out = []
        for element in models:
            if element["type"] == model_type:
                out.append(element)
        return out

    def load_model(self, model:str, context_length:int=None) ->  None:
        """Load a model with the given context length.
        
        :param str model: The models key
        :param int | None context_length: (Optional) length of the context
        """
        
        payload = {"model": model}
        if context_length != None: payload["context_length"] = context_length
        r = requests.post(self.api_url+"models/load/", headers=self.api_headers, json=payload)

        if r.status_code == 200:
            return r.json()
    
    def unload_model(self, model:str) -> None:
        """Unload a model"""
        payload = {"instance_id": model}
        r = requests.post(self.api_url+"models/unload/", headers=self.api_headers, json=payload)
        
        if r.status_code == 200:
            return r.json()
        

    def load_default_model(self):
        """Load the default model.
        
        The default model is defined in the `default_model` attribute and can be set with the `set_model` method.
        
        It will be loaded with the context length that was defined at the object's initialization. The context length is stored in the `context_length` attribute and can be changed with the `set_context_length` method.      
        
        Note that this will not load the default model if another model with the same key is already loaded, even if the loaded model has another context length.  
        """
        
        if self.default_model not in self.list_loaded_models():
            r = self.load_model(self.default_model, self.context_length)
            self.default_model_instance_id = r["instance_id"]
            return r
        else: 
            for element in self.list_models():
                for el in element["loaded_instances"]:
                    if el["id"] == self.default_model:
                        return el
    
    def unload_default_model(self):
        """Unloads the default model. Note that this will unload the currently set default model as per the `default_model` attribute."""
        if self.default_model_instance_id == None:
            return self.unload_model(self.default_model)
        else: 
            return self.unload_model(self.default_model_instance_id)
    
    def unload_all_models(self) -> None:
        """Unloads all currently loaded models"""
        for element in self.list_loaded_models():
            self.unload_model(element)    

class ModelType(enum.StrEnum):
    """String enum for a model type. 
    
    Currently supported model types by LMS: 
    * LLM
    * DECISION
    * EMBEDDING
    """
    LLM = "llm"
    DECISION = "decision"
    EMBEDDING = "embedding"      
        
       
from .chat import Chat, ReasoningEffort
from .decisions import Choice, Decision, Noul, Question, Score
from .stream_events import StreamEvent

__all__ = [
    "Chat",
    "ReasoningEffort",
    "Choice",
    "Client",
    "ModelType",
    "Decision",
    "Noul",
    "Question",
    "Score",
    "StreamEvent",
]


if __name__ == "__main__":
    pass
    
