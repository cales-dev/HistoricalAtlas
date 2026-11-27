from models.battle_marker import BattleMarker, Faction, BattleOutcome

battles_list: list[BattleMarker] = [
    BattleMarker(
        id=1,
        name="Siege of Toulon",
        description="An early military success of Napoleon Bonaparte, leading to his promotion to brigadier general.",
        longitude=5.928,
        latitude=43.125,
        start_date="1793-08-29",
        end_date="1793-12-19",
        factions=[
            Faction(id=1, name="French", outcome=BattleOutcome.VICTORY),
            Faction(id=2, name="British", outcome=BattleOutcome.DEFEAT),
            Faction(id=3, name="Spanish", outcome=BattleOutcome.DEFEAT),
            Faction(id=5, name="Neapolitan", outcome=BattleOutcome.DEFEAT),
            Faction(id=6, name="Sardinian", outcome=BattleOutcome.DEFEAT),
            Faction(id=7, name="French Royalists", outcome=BattleOutcome.DEFEAT)
        ]
    ),
    BattleMarker(
        id=2,
        name="Battle of Montenotte",
        description="Napoleon's first major victory during the Italian campaign against Austrian forces.",
        longitude=8.2667,
        latitude=44.4000,
        start_date="1796-04-12",
        end_date="1796-04-12",
        factions=[
            Faction(id=1, name="French", outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", outcome=BattleOutcome.DEFEAT)
        ]
    ),
    BattleMarker(
        id=3,
        name="Battle of Lodi",
        description="A French victory over the Austrian rearguard that opened the way towards Milan.",
        longitude=9.5089,
        latitude=45.3192,
        start_date="1796-05-10",
        end_date="1796-05-10",
        factions=[
            Faction(id=1, name="French", outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", outcome=BattleOutcome.DEFEAT)
        ]
    ),
    BattleMarker(
        id=4,
        name="Battle of Arcole",
        description="A three-day battle in which Napoleon defeated Austrian forces attempting to relieve Mantua.",
        longitude=11.2775,
        latitude=45.3572,
        start_date="1796-11-15",
        end_date="1796-11-17",
        factions=[
            Faction(id=1, name="French", outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", outcome=BattleOutcome.DEFEAT)
        ]
    ),
    BattleMarker(
        id=5,
        name="Battle of Rivoli",
        description="A decisive French victory that ended Austrian hopes of relieving the besieged city of Mantua.",
        longitude=10.8167,
        latitude=45.5667,
        start_date="1797-01-14",
        end_date="1797-01-15",
        factions=[
            Faction(id=1, name="French", outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", outcome=BattleOutcome.DEFEAT)
        ]
    )
]