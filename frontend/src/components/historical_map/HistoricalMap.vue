<script setup lang="ts">
    import Leaflet from 'leaflet'
    import swordImg from '../../assets/swords.svg'
    import 'leaflet/dist/leaflet.css';
    import './HistoricalMap.css';
    import { onMounted } from 'vue'
    import { ZoomService } from '../../services/internal/map-zoom.service.ts'
    import {BattleService} from '../../services/http/battleService.ts'
    import type { BattleMarker } from '../../models/BattlesDto/BattleMarker.ts';


    const battleService = new BattleService();
    const zoomService = new ZoomService();

    const emit = defineEmits<{
        'battle-selected': [battle: BattleMarker]
    }>()
    onMounted(async () => {
        // const swordIcon = new Leaflet.Icon({
        //     iconUrl: swordImg,
        //     iconSize: [32, 32],
        //     iconAnchor: [16, 16]
        // });
        
        const map = Leaflet.map('map').setView([50.0, 10.0], 4);

        Leaflet.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
        }).addTo(map);
        
        zoomService.updateZoomLevel(map, map.getZoom());

        map.on('zoomend', () => {
            zoomService.updateZoomLevel(map, map.getZoom());
        });
        const battles = await battleService.getBattles();

        battles.forEach((battle) => {

            const swordIcon = new Leaflet.DivIcon({className: 'battle-marker', html: `
                    <img src="${swordImg}" />
                    <strong>${battle.name}</strong>
                    <span>${new Date(battle.start_date).getFullYear()}</span>
            `});
            const marker = Leaflet.marker(
                [battle.latitude, battle.longitude],
                { icon: swordIcon }
            ).addTo(map);

            // const popUpContent = `
            //     <div class="popup-content">
            //         <h3>${battle.name}</h3>
            //         <p>Year: ${new Date(battle.start_date).toLocaleDateString()} - ${new Date(battle.end_date).toLocaleDateString()}</p>
            //         <p>${battle.description}</p>
            //     </div>
            // `;

            // const popup = Leaflet.popup().setContent(popUpContent);
            // marker.bindPopup(popup);
            marker.on('click', () => {
                emit('battle-selected', battle);
            });
        });
        // const marker = Leaflet.marker(
        //     [43.1242, 5.9280],
        //     { icon: swordIcon }
        // ).addTo(map);

        // const popUpContent = `
        //     <div class="popup-content">
        //         <h3>Tolone</h3>
        //         <p>Year: 1793</p>
        //         <p>Details about the battle...</p>
        //     </div>
        // `;

        // const popup = Leaflet.popup().setContent(popUpContent);
        // marker.bindPopup(popup);
    });
</script>

<template>

  <div id="map" style="height: 100vh;"></div>
</template>