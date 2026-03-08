from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from app.simulator import MowerSimulator 

app = FastAPI(title="Lawn Mower Simulator API")

class LawnInfo(BaseModel):
    lawn_length: int
    lawn_breadth: int
    rocks_position: List[List[int]]

class MowerInput(BaseModel):
    lawn_info: LawnInfo
    lawn_mower_path: List[str]

@app.get("/")
def root():
    return {"message": "API is online"}

@app.post("/simulator")
def run_mower(data: MowerInput):
    try:
        sim = MowerSimulator(
            data.lawn_info.lawn_length, 
            data.lawn_info.lawn_breadth, 
            data.lawn_info.rocks_position
        )
        
        
        result = sim.run_mower(data.lawn_mower_path)
        return result
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))