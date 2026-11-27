from fastapi import FastAPI
from routers.battle_controller import router as battle_router
app = FastAPI()

app.include_router(battle_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}