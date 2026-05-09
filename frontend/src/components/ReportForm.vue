<template>
  <form @submit.prevent="submitReport">
    <label for="diagnosis">Diagnosis:</label>
    <input id="diagnosis" v-model="diagnosis" required />

    <label for="confidence">Confidence:</label>
    <input id="confidence" type="number" step="0.01" v-model.number="confidence" required />

    <label for="notes">Notes:</label>
    <textarea id="notes" v-model="notes"></textarea>

    <button type="submit">Save Report</button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import api from '../services/api'

const diagnosis = ref('')
const confidence = ref(0)
const notes = ref('')

async function submitReport() {
  const payload = { diagnosis: diagnosis.value, confidence: confidence.value, notes: notes.value }
  await api.post('/reports', payload)
  // handle success (e.g., navigate to report view)
}
</script>
