from fastapi import FastAPI
from sqlmodel import Session, select
from database import engine, AttackLog


app = FastAPI()

@app.get("/attacks")
def get_attacks():
    with Session(engine) as session:
        result = session.exec(select(AttackLog)).all()
        return result
