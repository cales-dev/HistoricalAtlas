from models.battle_marker import BattleMarker, Faction, BattleOutcome

WIKIMEDIA = "https://upload.wikimedia.org/wikipedia/commons"

# Historical flags
FRENCH_FLAG_1793 = f"{WIKIMEDIA}/4/4a/Flag_of_France_%281790%E2%80%931794%29.svg"
FRENCH_FLAG = f"{WIKIMEDIA}/c/c3/Flag_of_France.svg"
BRITISH_FLAG = f"{WIKIMEDIA}/f/f2/Flag_of_Great_Britain_%281707%E2%80%931800%29.svg"
SPANISH_FLAG = f"{WIKIMEDIA}/0/04/Flag_of_Spain_1785.svg"
AUSTRIAN_FLAG = f"{WIKIMEDIA}/7/7a/Flag_of_the_Habsburg_Monarchy.svg"
NEAPOLITAN_FLAG = f"{WIKIMEDIA}/c/c1/Flag_of_Kingdom_of_Naples_%281759-1806%3B_1815-1816%29.png"
SARDINIAN_FLAG = f"{WIKIMEDIA}/a/a1/War_Ensign_of_the_Savoyard_States_%281783-1802%29.gif"
ROYALIST_FLAG = f"{WIKIMEDIA}/1/13/Flag_of_Royalist_France.svg"

battles_list: list[BattleMarker] = [
    BattleMarker(
        id=1,
        name="Siege of Toulon",
        description="An early military success of Napoleon Bonaparte, leading to his promotion to brigadier general.",
        longitude=5.928,
        latitude=43.125,
        start_date="1793-09-18",
        end_date="1793-12-19",
        image_url=f"{WIKIMEDIA}/2/20/Napoleon_%C3%A0_Toulon_par_Edouard_Detaille.jpg",
        factions=[
            Faction(id=1, name="French", flag_url=FRENCH_FLAG_1793, casualties=1700, outcome=BattleOutcome.VICTORY),
            Faction(id=2, name="British", flag_url=BRITISH_FLAG, casualties=700, outcome=BattleOutcome.DEFEAT),
            Faction(id=3, name="Spanish", flag_url=SPANISH_FLAG, casualties=1200, outcome=BattleOutcome.DEFEAT),
            Faction(id=5, name="Neapolitan", flag_url=NEAPOLITAN_FLAG, casualties=None, outcome=BattleOutcome.DEFEAT),
            Faction(id=6, name="Sardinian", flag_url=SARDINIAN_FLAG, casualties=None, outcome=BattleOutcome.DEFEAT),
            Faction(id=7, name="French Royalists", flag_url=ROYALIST_FLAG, casualties=1500, outcome=BattleOutcome.DEFEAT)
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
        image_url=f"{WIKIMEDIA}/8/8a/Montenotte_1796.jpg",
        factions=[
            Faction(id=1, name="French", flag_url=FRENCH_FLAG, casualties=800, outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", flag_url=AUSTRIAN_FLAG, casualties=2500, outcome=BattleOutcome.DEFEAT)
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
        image_url=f"{WIKIMEDIA}/9/99/Battle_of_Lodi%2C_10_May_1796_%28by_Louis-Fran%C3%A7ois_Lejeune%29.jpg",
        factions=[
            Faction(id=1, name="French", flag_url=FRENCH_FLAG, casualties=350, outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", flag_url=AUSTRIAN_FLAG, casualties=2035, outcome=BattleOutcome.DEFEAT)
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
        image_url=f"{WIKIMEDIA}/d/dc/La_Bataille_du_Pont_d%27Arcole.jpg",
        factions=[
            Faction(id=1, name="French", flag_url=FRENCH_FLAG, casualties=4800, outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", flag_url=AUSTRIAN_FLAG, casualties=6200, outcome=BattleOutcome.DEFEAT)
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
        image_url=f"{WIKIMEDIA}/d/db/Napoleon_at_the_Battle_of_Rivoli.jpg",
        factions=[
            Faction(id=1, name="French", flag_url=FRENCH_FLAG, casualties=3200, outcome=BattleOutcome.VICTORY),
            Faction(id=4, name="Austrian", flag_url=AUSTRIAN_FLAG, casualties=12000, outcome=BattleOutcome.DEFEAT)
        ]
    )
]