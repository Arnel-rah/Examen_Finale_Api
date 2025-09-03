from typing import List
from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()


class Phone(BaseModel):
    identifier: str
    brand: str
    model: str
    characteristics: object

phone_list: List[Phone] = []

@app.get('/health')
def health_ok():
    return Response(content="OK", status_code=200, media_type="text/plain")


@app.post('/phones')
def add_phone():
    def create_phone(phone_payload: List[Phone]):
        phone_list.extend(phone_payload)
    phone_list = serialize_phone()
    return JSONResponse(content=phone_list, status_code=201, media_type="application/json")

def serialize_phone():
    phone_serialized = []
    for p in phone_list:
        phone_serialized.append(p.model_dump())
    return phone_serialized

@app.get('/phones')
def list_phone():
    return JSONResponse(content=serialize_phone(), status_code=200, media_type="application/json")

@app.get('/phones/{id}')
def list_phone_id(id: str):
    for p in phone_list:
        if p.identifier == id:
            return JSONResponse(content=phone_list, status_code=200, media_type="application/json")
        else: 
            return JSONResponse(message = "Phone introuver ", status_code=404, media_type="application/json")




