from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# SECURITY: Only allow your specific app to talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace * with your domain
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserData(BaseModel):
    username: str
    secret_key: str

@app.get("/")
def read_root():
    return {"status": "Online", "version": "1.0.0_Enterprise"}

@app.post("/secure-calculate")
async def calculate(data: UserData):
    # Professional logic happens here, hidden from the user
    if data.secret_key == "top-secret-123":
        result = {"access": "granted", "secure_data": [45, 88, 12, 99, 34]}
        return result
    raise HTTPException(status_code=403, detail="Unauthorized Access")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)