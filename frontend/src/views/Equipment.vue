<template>
  <div class="equipment">
    <div class="header-actions">
      <el-input
        v-model="searchText"
        placeholder="搜索设备"
        prefix-icon="Search"
        style="width: 300px"
      />
      <el-select v-model="filterStatus" placeholder="状态" clearable style="width: 150px">
        <el-option label="可用" value="available" />
        <el-option label="使用中" value="in_use" />
        <el-option label="维护中" value="maintenance" />
      </el-select>
      <el-button type="primary" @click="fetchData">刷新</el-button>
    </div>

    <el-table :data="filteredEquipment" stripe v-loading="loading">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="设备名称" />
      <el-table-column prop="type" label="类型" />
      <el-table-column prop="category" label="分类" />
      <el-table-table prop="location" label="位置" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="getStatusType(row.status)">
            {{ getStatusLabel(row.status) }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150">
        <template #default="{ row }">
          <el-button link type="primary" @click="viewDetail(row.id)">查看</el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()

const loading = ref(false)
const equipment = ref([])
const searchText = ref('')
const filterStatus = ref('')

const filteredEquipment = computed(() => {
  let result = equipment.value

  if (searchText.value) {
    result = result.filter(e =>
      e.name.includes(searchText.value) ||
      e.type?.includes(searchText.value)
    )
  }

  if (filterStatus.value) {
    result = result.filter(e => e.status === filterStatus.value)
  }

  return result
})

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

const viewDetail = (id) => {
  router.push(`/equipment/${id}`)
}

const fetchData = async () => {
  loading.value = true
  const token = localStorage.getItem('token')
  try {
    const response = await axios.get('http://localhost:8000/api/equipment/', {
      headers: { Authorization: `Bearer ${token}` }
    })
    equipment.value = response.data
  } catch (error) {
    console.error('Failed to fetch equipment:', error)
  } finally {
    loading.value = false
  }
}

onMounted(fetchData)
</script>

<style scoped>
.equipment {
  padding: 20px;
}

.header-actions {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}
</style>
