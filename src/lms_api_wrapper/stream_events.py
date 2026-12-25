from enum import StrEnum


class StreamEvent():
    """
    Enum Constants for the chat stream api
    """
    class __Chat(StrEnum):
        START = "chat.start"
        END   = "chat.end"
    
    class __ModelLoad(StrEnum):
        START    = "model_load.start"
        PROGRESS = "model_load.progress"
        END      = "model_load.end"
    
    class __PromptProcessing(StrEnum):
        START    = "prompt_processing.start"
        PROGRESS = "prompt_processing.progress"
        END      = "prompt_processing.end"
    
    class __Reasoning(StrEnum):
        START = "reasoning.start"
        DELTA = "reasoning.delta"
        END   = "reasoning.end"
        
    class __ToolCall(StrEnum):
        START     = "tool_call.start"
        ARGUMENTS = "tool_call.arguments"
        SUCCESS   = "tool_call.success"
        FAILURE   = "tool_call.failure"
    
    class __Message(StrEnum):
        START = "message.start"
        DELTA = "message.delta"
        END   = "message.end"
        
        
    CHAT = __Chat
    MODEL_LOAD = __ModelLoad
    PROMPT_PROCESSING = __PromptProcessing
    REASONING = __Reasoning
    TOOL_CALL = __ToolCall
    MESSAGE = __Message
    ERROR = "error"

