from __future__ import annotations

from . import Client
import requests
import enum



class Decision:
    def __init__(self, client:Client, state:str, model:str|None=None):
        """Initialize a Decision
        
        :param client:
        :param state: The state that the decision is in
        :param model: The model name if it is different to the `client`'s default model
        """
        
        self.client = client
        self.state = state
        
        if model == None:
            self.model:str = self.client.default_model
        else:
            self.model:str = model
    
    def setState(self, state:str):
        """Set the state that the decision is in."""
        self.state = state
    
    def decide(self, question:Question, *questions:Question):
        """Let the decision model decide.
        
        :param Question question: At least one question is required
        :param Question questions: (Optional) Any more questions
        """
        qsts:list[Question] = [question]
        qsts.extend(list(questions))

        qsts:list[tuple] = [el.serialize() for el in qsts]
        
        questions_body = {}
        for element in qsts:
            questions_body[element[0]] = element[1]
        
        request_body = {
            "model": self.model,
            "state": self.state,
            "questions": questions_body   
        }
        
        r = requests.post(self.client.decision_api_url + "systemone", json=request_body, headers=self.client.api_headers)

        if r.status_code == 200:
            return r.json()
        

class Question:
    class QuestionType(enum.StrEnum):
        CHOICE = "choice"
        SCORE = "score"
        NOUL = "noul"
        
    def __init__(self, name:str, question:str, question_type:QuestionType|str="noul"):
        """Initialize a question.
        
        :param str name: The name of the question
        :param str question: The question
        :param str | QuestionType question_type: The type of the question. Use the helper enum `Question.QuestionType` for this. Will default to noul
        """
        
        self.questionType = str(question_type)
        self.question = question
        self.criteria = None
        self.name = name
    
    def serialize(self) -> tuple:
        """Serializes the object for usage in the request to the server."""
        
        if self.criteria == None:
            return (self.name, {"type": self.questionType, "instructions": self.question})
        else: 
            return (self.name, {"type": self.questionType, "instructions": self.question, "criteria": self.criteria})
        

class Choice(Question):
    def __init__(self, name:str, question:str, criteria:dict[str, str|None]):
        """Initialize a question of type choice.
        
        :param str name: The name of the question
        :param str question: The question
        :param dict[str, str | None] criteria: The choices as a dict.
        """
        super().__init__(name=name, question=question, question_type=self.QuestionType.CHOICE)
        self.criteria = criteria

class Score(Question):
    def __init__(self, name:str, question:str, criteria:tuple|list):
        """Initialize a question of type score.
        
        :param str name: The name of the question
        :param str question: The question
        :param tuple | list criteria: The choices as a dict.
        """
        super().__init__(name=name, question=question, question_type=self.QuestionType.SCORE)
        self.criteria = list(criteria)

class Noul(Question):
    def __init__(self, name:str, question:str, true:str|None=None, false:str|None=None):
        """Initialize a question of type score.
        
        :param str name: The name of the question
        :param str question: The question
        :param str | None true: (Optional) The true statement (an equal statement will produce a score of 1)
        :param str | None false: (Optional) The false statement (an equal statement will produce a score of 0)
        """
        super().__init__(name=name, question=question, question_type=self.QuestionType.NOUL)
        if true != None and false != None:
            self.criteria = {True: true, False: false}
        
        self.criteria = None
        
    
    
    