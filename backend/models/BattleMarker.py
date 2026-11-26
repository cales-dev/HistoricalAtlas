from enum import Enum
from datetime import date
from pydantic import BaseModel, Field, model_validator

class BattleOutcome(str, Enum):
    VICTORY = "Victory"
    PYRRHIC_VICTORY = "Pyrrhic Victory"
    DEFEAT = "Defeat"
    DRAW = "Draw"
    UNKNOWN = "Unknown"

class Faction(BaseModel):
    id: int
    name: str 
    description: str | None = None
    casualties: int | None = Field(default=None,ge=0, description="The number of casualties for the faction")
    flag_url: str | None = None
    outcome: BattleOutcome | None = None

class BattleMarker(BaseModel):
    id: int = Field(..., gt=0, description="The unique identifier for the battle marker")
    name: str = Field(..., min_length=2, max_length=100, description="The name of the battle")
    start_date: date = Field(..., description="The start date of the battle")
    end_date: date = Field(..., description="The end date of the battle")

    @model_validator(mode="after")
    def validate_dates(self):
        start_date = self.start_date
        end_date = self.end_date
        if start_date and end_date and start_date > end_date:
            raise ValueError("start_date must be before or equal to end_date")
        return self
    
    latitude: float = Field(..., ge=-90, le=90, description="The latitude of the battle location")
    longitude: float = Field(..., ge=-180, le=180, description="The longitude of the battle location")
    description: str = Field(..., min_length=1, description="A brief description of the battle")
    image_url: str | None = None 
    notes: str | None = None
    factions: list[Faction] = []