from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get("/data")
def get_data():
    df = pd.read_csv("students_complete.csv").fillna("")
    return df.to_dict(orient="records")

