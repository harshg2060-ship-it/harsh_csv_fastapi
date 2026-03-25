from fastapi import FastAPI as fastapi
app = fastapi()

@app.get("/")
def home():
    return "Hello, World!"

