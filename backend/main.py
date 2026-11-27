from fastapi import FastAPI
from routers.battle_controller import router as battle_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(battle_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Hello World"}