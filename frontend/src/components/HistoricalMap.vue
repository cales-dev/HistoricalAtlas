<script setup lang="ts">
    import Leaflet from 'leaflet'
    import swordImg from '../assets/swords.svg'
    import 'leaflet/dist/leaflet.css';
    import './HistoricalMap.css';

    import { onMounted } from 'vue'

    onMounted(() => {
        // const swordIcon = new Leaflet.Icon({
        //     iconUrl: swordImg,
        //     iconSize: [32, 32],
        //     iconAnchor: [16, 16]
        // });

        const swordIcon = new Leaflet.DivIcon({className: 'battle-marker', html: `
            <img src="${swordImg}" />
            <strong>Tolone</strong>
            <span>1793</span>
        `});

        const map = Leaflet.map('map').setView([50.0, 10.0], 4);

        Leaflet.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
        }).addTo(map);

        const marker = Leaflet.marker(
            [43.1242, 5.9280],
            { icon: swordIcon }
        ).addTo(map);

        const popUpContent = `
            <div class="popup-content">
                <h3>Tolone</h3>
                <p>Year: 1793</p>
                <p>Details about the battle...</p>
            </div>
        `;

        const popup = Leaflet.popup().setContent(popUpContent);
        marker.bindPopup(popup);
    });
</script>

<template>

  <div id="map" style="height: 100vh;"></div>
</template>