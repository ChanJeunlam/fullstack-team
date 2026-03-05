import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useEquipmentStore = defineStore('equipment', () => {
  const equipment = ref([])
  const loading = ref(false)

  const fetchEquipment = async (filters = {}) => {
    loading.value = true
    try {
      const response = await axios.get('http://localhost:8000/api/equipment/', {
        params: filters
      })
      equipment.value = response.data
    } catch (error) {
      console.error('Failed to fetch equipment:', error)
    } finally {
      loading.value = false
    }
  }

  const createEquipment = async (data) => {
    try {
      const response = await axios.post('http://localhost:8000/api/equipment/', data)
      equipment.value.push(response.data)
      return response.data
    } catch (error) {
      throw error
    }
  }

  return {
    equipment,
    loading,
    fetchEquipment,
    createEquipment
  }
})
