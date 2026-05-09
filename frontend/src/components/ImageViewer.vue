<template>
  <div class="image-viewer">
    <img :src="imageSrc" alt="Medical Image" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
const props = defineProps({ imageSrc: String })
</script>

<style scoped>
.image-viewer img {
  max-width: 100%;
  height: auto;
}
</style>
