import type { Faction } from "./Faction"

export interface BattleMarker {
    id: number 
    name: string 
    start_date: Date
    end_date: Date
    latitude: number
    longitude: number   
    description: string 
    image_url: string
    notes: string 
    factions: Faction[]
}
    
