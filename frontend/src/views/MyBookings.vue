<template>
  <div class="my-bookings">
    <div class="header-actions">
      <el-select v-model="filterStatus" placeholder="筛选状态" clearable style="width: 150px">
        <el-option label="待审批" value="pending" />
        <el-option label="已批准" value="approved" />
        <el-option label="已拒绝" value="rejected" />
        <el-option label="进行中" value="in_progress" />
        <el-option label="已完成" value="completed" />
        <el-option label="已取消" value="cancelled" />
      </el-select>
      <el-button type="primary" @click="fetchData">刷新</el-button>
    </div>

    <el-table :data="filteredBookings" stripe v-loading="loading">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="equipment.name" label="设备" />
      <el-table-column prop="start_time" label="开始时间">
        <template #default="{ row }">
          {{ formatTime(row.start_time) }}
        </template>
      </el-table-column>
      <el-table-column prop="end_time" label="结束时间">
        <template #default="{ row }">
          {{ formatTime(row.end_time) }}
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="getStatusType(row.status)">
            {{ getStatusLabel(row.status) }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="purpose" label="用途" show-overflow-tooltip />
    </el-table>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

const loading = ref(false)
const bookings = ref([])
const filterStatus = ref('')

const filteredBookings = computed(() => {
  if (!filterStatus.value) return bookings.value
  return bookings.value.filter(b => b.status === filterStatus.value)
})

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

const getStatusLabel = (status) => {
  const labels = {
    pending: '待审批',
    approved: '已批准',
    rejected: '已拒绝',
    in_progress: '进行中',
    completed: '已完成',
    cancelled: '已取消'
  }
  return labels[status] || status
}

const formatTime = (time) => {
  return new Date(time).toLocaleString('zh-CN')
}

const fetchData = async () => {
  loading.value = true
  const token = localStorage.getItem('token')
  if (token) {
    try {
      const response = await axios.get('http://localhost:8000/api/bookings/mine', {
        headers: { Authorization: `Bearer ${token}` }
      })
      bookings.value = response.data
    } catch (error) {
      console.error('Failed to fetch bookings:', error)
    }
  }
  loading.value = false
}

onMounted(fetchData)
</script>

<style scoped>
.my-bookings {
  padding: 20px;
}

.header-actions {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}
</style>
