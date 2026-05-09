import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '../views/Dashboard.vue'
import ImageAnalysis from '../views/ImageAnalysis.vue'
import ReportView from '../views/ReportView.vue'

const routes = [
  { path: '/', name: 'Dashboard', component: Dashboard },
  { path: '/analysis', name: 'ImageAnalysis', component: ImageAnalysis },
  { path: '/report/:id', name: 'ReportView', component: ReportView, props: true },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
