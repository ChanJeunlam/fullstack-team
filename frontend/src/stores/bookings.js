import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useBookingsStore = defineStore('bookings', () => {
  const bookings = ref([])
  const myBookings = ref([])
  const loading = ref(false)

  const fetchBookings = async (filters = {}) => {
    loading.value = true
    try {
      const response = await axios.get('http://localhost:8000/api/bookings/', {
        params: filters
      })
      bookings.value = response.data
    } catch (error) {
      console.error('Failed to fetch bookings:', error)
    } finally {
      loading.value = false
    }
  }

  const fetchMyBookings = async () => {
    loading.value = true
    try {
      const response = await axios.get('http://localhost:8000/api/bookings/mine')
      myBookings.value = response.data
    } catch (error) {
      console.error('Failed to fetch my bookings:', error)
    } finally {
      loading.value = false
    }
  }

  const createBooking = async (data) => {
    try {
      const response = await axios.post('http://localhost:8000/api/bookings/', data)
      myBookings.value.push(response.data)
      return response.data
    } catch (error) {
      throw error
    }
  }

  return {
    bookings,
    myBookings,
    loading,
    fetchBookings,
    fetchMyBookings,
    createBooking
  }
})
