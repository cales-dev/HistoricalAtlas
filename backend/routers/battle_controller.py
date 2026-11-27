from fastapi import APIRouter, Depends, HTTPException

from models.battle_marker import BattleMarker
from services.battle_service import get_battles_list
router = APIRouter(
    prefix="/battles",
    tags=["battles"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=list[BattleMarker])
async def get_battles():
    battles = await get_battles_list()
    return battles