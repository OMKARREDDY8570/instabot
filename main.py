from fastapi import FastAPI, Request
from app.webhook import handle_webhook, verify_webhook

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/webhook")
def verify(request: Request):
    return verify_webhook(request)

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    return handle_webhook(data)
