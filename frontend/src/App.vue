<script setup lang="ts">
  import { ref } from 'vue'
  import type { BattleMarker } from './models/BattlesDto/BattleMarker'
  import HistoricalMap from './components/historical_map/HistoricalMap.vue'
  import BattleDetails from './components/battle_details/BattleDetails.vue'

const selectedBattle = ref<BattleMarker | null>(null)

  function selectBattle(battle: BattleMarker) {
    selectedBattle.value = battle;
  }

  function closeBattleDetails() {
    selectedBattle.value = null;
  }
</script>

<template>
  <HistoricalMap @battle-selected="selectBattle" />
  <BattleDetails v-if="selectedBattle" :battle="selectedBattle" @close="closeBattleDetails" />
</template>
