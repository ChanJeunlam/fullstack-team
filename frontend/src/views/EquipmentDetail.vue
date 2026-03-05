<template>
  <div class="equipment-detail" v-if="equipment">
    <el-page-header @ @click="$router.back()" content="设备详情" />

    <el-card style="margin-top: 20px">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="设备名称">{{ equipment.name }}</el-descriptions-item>
        <el-descriptions-item label="设备类型">{{ equipment.type }}</el-descriptions-item>
        <el-descriptions-item label="分类">{{ equipment.category }}</el-descriptions-item>
        <el-descriptions-item label="位置">{{ equipment.location }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="getStatusType(equipment.status)">
            {{ getStatusLabel(equipment.status) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="描述" :span="2">
          {{ equipment.description || '暂无描述' }}
        </el-descriptions-item>
      </el-descriptions>

      <div style="margin-top: 20px">
        <el-button type="primary" @click="$router.push('/bookings/create')">
          预约设备
        </el-button>
      </div>
    </el-card>
  </div>
  <el-skeleton v-else />
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

const route = useRoute()
const equipment = ref(null)

const getStatusType = (status) => {
  const types = {
    available: 'success',
    in_use: 'warning',
    maintenance: 'danger'
  }
  return types[status] || ''
}

const getStatusLabel = (status) => {
  const labels = {
    available: '可用',
    in_use: '使用中',
    maintenance: '维护中'
  }
  return labels[status] || status
}

onMounted(async () => {
  const id = route.params.id
  const token = localStorage.getItem('token')
  try {
    const response = await axios.get(`http://localhost:8000/api/equipment/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    equipment.value = response.data
  } catch (error) {
    console.error('Failed to fetch equipment:', error)
  }
})
</script>

<style scoped>
.equipment-detail {
  padding: 20px;
}
</style>
