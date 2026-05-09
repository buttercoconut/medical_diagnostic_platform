import { createStore } from 'vuex'

export default createStore({
  state: {
    patient: null,
    images: [],
    analysis: null,
    report: null,
  },
  mutations: {
    setPatient(state, patient) { state.patient = patient }
    , setImages(state, images) { state.images = images }
    , setAnalysis(state, analysis) { state.analysis = analysis }
    , setReport(state, report) { state.report = report }
  },
  actions: {
    // API calls will be dispatched here
  },
})
