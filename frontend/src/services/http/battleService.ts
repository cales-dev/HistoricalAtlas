import type { BattleMarker } from "../../models/BattlesDto/BattleMarker";

export class BattleService {
    async getBattles(): Promise<BattleMarker[]> {
        return fetch(`${import.meta.env.VITE_API_URL}/battles/`)
            .then((response) => {
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                return response.json();
            })
            .then((data) => {
                return data as BattleMarker[];
            });
    }
} 