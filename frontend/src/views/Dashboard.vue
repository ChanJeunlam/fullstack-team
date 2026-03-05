<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-value">{{ equipmentCount }}</div>
          <div class="stat-label">设备总数</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-value">{{ availableCount }}</div>
          <div class="stat-label">可用设备</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-value">{{ myBookingsCount }}</div>
          <div class="stat-label">我的预约</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-value">{{ todayBookings }}</div>
          <div class="stat-label">今日预约</div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-title">最近预约</div>
          </template>
          <el-table :data="recentBookings" stripe>
            <el-table-column prop="equipment.name" label="设备" />
            <el-table-column prop="start_time" label="开始时间">
              <template #default="{ row }">
                {{ formatTime(row.start_time) }}
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)">{{ row.status }}</el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-title">可用设备</div>
          </template>
          <el-table :data="availableEquipment" stripe>
            <el-table-column prop="name" label="设备名称" />
            <el-table-column prop="type" label="类型" />
            <el-table-column prop="location" label="位置" />
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

const equipment = ref([])
const bookings = ref([])
const loading = ref(false)

const recentBookings = computed(() => bookings.value.slice(0, 5))
const availableEquipment = computed(() =>
  equipment.value.filter(e => e.status === 'available').slice(0, 5)
)

const equipmentCount = computed(() => equipment.value.length)
const availableCount = computed(() => equipment.value.filter(e => e.status === 'available').length)
const myBookingsCount = computed(() => bookings.value.length)
const todayBookings = computed(() => {
  const today = new Date().toDateString()
  return bookings.value.filter(b => new Date(b.start_time).toDateString() === today).length
})

const formatTime = (time) => {
  return new Date(time).toLocaleString('zh-CN')
}

const getStatusType = (status) => {
  const types = {
    pending: 'info',
    approved: 'success',
    rejected: 'danger',
    in_progress: 'warning',
    completed: '',
    cancelled: 'info'
  }
  return types[status] || ''
}

onMounted(async () => {
  loading.value = true
  const token = localStorage.getItem('token')
  if (token) {
    try {
      const eqResponse = await axios.get('http://localhost:8000/api/equipment/', {
        headers: { Authorization: `Bearer ${token}` }
      })
      equipment.value = eqResponse.data

      const bkResponse = await axios.get('http://localhost:8000/api/bookings/mine', {
        headers: { Authorization: `Bearer ${token}` }
      })
      bookings.value = bkResponse.data
    } catch (error) {
      console.error('Failed to load data:', error)
    }
  }
  loading.value = false
})
</script>

<style scoped>
.dashboard {
  padding: 20px;
}

.stat-card {
  text-align: center;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #2563EB;
}

.stat-label {
  margin-top: 8px;
  color: #6B7280;
}

.card-title {
  font-size: 16px;
  font-weight: 500;
}
</style>
