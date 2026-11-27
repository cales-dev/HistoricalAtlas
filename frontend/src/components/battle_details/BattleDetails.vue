<script setup lang="ts">
import type { BattleMarker } from '../../models/BattlesDto/BattleMarker'
import './BattleDetails.css'

defineProps<{
    battle: BattleMarker
}>()

const emit = defineEmits<{
    close: []
}>()

function formatDate(value: Date): string {
    return new Date(value).toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'long',
        year: 'numeric',
        timeZone: 'UTC'
    });
}

function formatDateRange(start: Date, end: Date): string {
    if (start === end) {
        return formatDate(start);
    }

    return `${formatDate(start)} — ${formatDate(end)}`;
}

</script>

<template>
    <aside class="battle-details">
        <div class="battle-details-content">
            <header class="battle-header">
                <span>Historical Atlas / Battle Record</span>

                <button
                    class="close-button"
                    aria-label="Close battle details"
                    @click="emit('close')"
                >
                    ×
                </button>
            </header>

            <img
                v-if="battle.image_url"
                :src="battle.image_url"
                :alt="battle.name"
                class="battle-image"
            />

            <h1>{{ battle.name }}</h1>

            <p class="battle-date">
                {{ formatDateRange(battle.start_date, battle.end_date) }}
            </p>

            <section>
                <h2>Belligerents</h2>

                <div class="factions">
                    <div
                        v-for="faction in battle.factions"
                        :key="faction.id"
                        class="faction"
                    >
                        <img
                            v-if="faction.flag_url"
                            :src="faction.flag_url"
                            :alt="faction.name"
                            class="faction-flag"
                        />

                        <strong>{{ faction.name }}</strong>

                        <span
                            class="outcome"
                            :data-outcome="faction.outcome"
                        >
                            {{ faction.outcome ?? 'Unknown' }}
                        </span>
                    </div>
                </div>
            </section>

            <section>
                <h2>Historical overview</h2>
                <p>{{ battle.description }}</p>
            </section>

            <section>
                <h2>Estimated casualties</h2>

                <div
                    v-for="faction in battle.factions"
                    :key="faction.id"
                    class="casualty-row"
                >
                    <span>{{ faction.name }}</span>
                    <strong>
                        {{ faction.casualties?.toLocaleString('en-GB') ?? 'Unknown' }}                    
                    </strong>
                </div>
            </section>

            <section v-if="battle.notes">
                <h2>Notes</h2>
                <p>{{ battle.notes }}</p>
            </section>

            <footer class="battle-coordinates">
                {{ battle.latitude }}, {{ battle.longitude }}
            </footer>
        </div>
    </aside>
</template>