
from fastapi import FastAPI

app=FastAPI()

@app.get("/convert")
def convert_inr_to_usd(amt:float)->dict[str,float]:
    return {"USD":amt/94.5}