from fastapi import FastAPI, APIRouter

app = FastAPI()

router = APIRouter()

@router.post("/signals")
def test_signal():
    return {"message": "signals working"}

app.include_router(router)

@app.get("/")
def root():
    return {"message": "IMS is running"}