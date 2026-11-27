import type { BattleOutcome } from "./BattleOutcome"

export interface Faction {
    id: number
    name: string
    description: string 
    casualties: number 
    flag_url: string 
    outcome: BattleOutcome 
}