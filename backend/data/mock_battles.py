from models.battle_marker import BattleMarker, Faction

battles_list: list[BattleMarker] = [
    BattleMarker(id=1, name="Battle of Toulon", description="The first battle of Napoleon Bonaparte", longitude=5.928, latitude=43.125, start_date="1793-09-18", end_date="1793-12-18", factions=[Faction(id=1, name="French"), Faction(id=2, name="British")])
]