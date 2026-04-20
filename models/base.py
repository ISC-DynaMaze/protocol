from pydantic import BaseModel


class RequestBase(BaseModel):
    type: str


class ResponseBase(BaseModel):
    type: str
