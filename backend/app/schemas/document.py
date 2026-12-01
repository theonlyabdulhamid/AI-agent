from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class QuestionResponse(BaseModel):
    answer: str
    source: list[str]


class DocumentResponse(BaseModel):
    filename: str
    message: str
