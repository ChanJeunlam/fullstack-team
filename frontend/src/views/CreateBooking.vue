<template>
  <div class="create-booking">
    <el-page-header @back="$router.back()" content="创建预约" />

    <el-card style="margin-top: 20px">
      <el-form :model="form" :rules rules ref="formRef" label-width="100px">
        <el-form-item label="设备" prop="equipment_id" required>
          <el-select
            v-model="form.equipment_id"
            placeholder="请选择设备"
            style="width: 100%"
          >
            <el-option
              v-for="eq in availableEquipment"
              :key="eq.id"
              :label="eq.name"
              :value="eq.id"
            >
              {{ eq.name }} ({{ eq.location }})
            </el-option>
          </el-select>
        </el-form-item>

        <el-form-item label="开始时间" prop="start_time" required>
          <el-date-picker
            v-model="form.start_time"
            type="datetime"
            placeholder="选择开始时间"
            style="width: 100%"
          />
        </el-form-item>

        <el-form-item label="结束时间" prop="end_time" required>
          <el-date-picker
            v-model="form.end_time"
            type="datetime"
            placeholder="选择结束时间"
            style="width: 100%"
          />
        </el-form-item>

        <el-form-item label="用途" prop="purpose">
          <el-input
            v-model="form.purpose"
            type="textarea"
            placeholder="请输入使用用途"
            :rows="3"
          />
        </el-form-item>

        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            提交预约
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const router = useRouter()

const formRef = ref()
const loading = ref(false)

const form = ref({
  equipment_id: null,
  start_time: null,
  end_time: null,
  purpose: ''
})

const equipment = ref([])
const availableEquipment = computed(() =>
  equipment.value.filter(e => e.status === 'available')
)

const rules = {
  equipment_id: [{ required: true, message: '请选择设备', trigger: 'change' }],
  start_time: [{ required: true, message: '请选择开始时间', trigger: 'change' }],
  end_time: [{ required: true, message: '请选择结束时间', trigger: 'change' }]
}

const handleSubmit = async () => {
  await formRef.value.validate()

  if (form.value.start_time >= form.value.end_time) {
    ElMessage.error('结束时间必须晚于开始时间')
    return
  }

  loading.value = true
  const token = localStorage.getItem('token')
  try {
    await axios.post('http://localhost:8000/api/bookings/', {
      equipment_id: form.value.equipment_id,
      start_time: form.value.start_time.toISOString(),
      end_time: form.value.end_time.toISOString(),
      purpose: form.value.purpose
    }, {
      headers: { Authorization: `Bearer ${token}` }
    })
    ElMessage.success('预约创建成功')
    router.push('/bookings/mine')
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '创建失败')
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  const token = localStorage.getItem('token')
  if (token) {
    try {
      const response = await axios.get('http://localhost:8000/api/equipment/', {
        headers: { Authorization: `Bearer ${token}` }
      })
      equipment.value = response.data
    } catch (error) {
      console.error('Failed to fetch equipment:', error)
    }
  }
})
</script>

<style scoped>
.create-booking {
  padding: 20px;
}
</style>
