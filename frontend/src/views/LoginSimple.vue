<template>
  <div style="padding: 20px;">
    <h1>实验室管理系统 - 登录测试</h1>

    <div style="max-width: 400px; margin: 20px auto; padding: 20px; border: 1px solid #ccc;">
      <h3>登录</h3>
      <div style="margin-bottom: 15px;">
        <label>用户名:</label>
        <input v-model="form.username" type="text" style="width: 100%; margin-top: 5px; padding: 8px;">
      </div>
      <div style="margin-bottom: 15px;">
        <label>密码:</label>
        <input v-model="form.password" type="password" style="width: 100%; margin-top: 5px; padding: 8px;">
      </div>
      <button @click="handleLogin" :disabled="loading" style="padding: 10px 20px; cursor: pointer;">
        {{ loading ? '登录中...' : '登录' }}
      </button>
      <div style="margin-top: 15px;">
        没有账号？<a href="/register" style="color: blue;">注册</a>
      </div>
    </div>

    <div v-if="message" :style="{ color: isError ? 'red' : 'green', marginTop: '20px' }">
      {{ message }}
    </div>

    <div style="margin-top: 30px; border-top: 1px solid #ccc; padding-top: 20px;">
      <h3>测试 API 连接</h3>
      <button @click="testBackend" style="padding: 10px 20px; cursor: pointer;">
        测试后端
      </button>
      <div v-if="backendStatus" style="margin-top: 10px; color: green;">
        {{ backendStatus }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import axios from 'axios'

const form = reactive({
  username: '',
  password: ''
})
const loading = ref(false)
const message = ref('')
const isError = ref(false)
const backendStatus = ref('')

const handleLogin = async () => {
  if (!form.username || !form.password) {
    message.value = '请填写用户名和密码'
    isError.value = true
    return
  }

  loading.value = true
  try {
    const response = await axios.post('http://localhost:8000/api/auth/login', {
      username: form.username,
      password: form.password
    })
    localStorage.setItem('token', response.data.access_token)
    message.value = '登录成功！正在跳转...'
    isError.value = false
    setTimeout(() => {
      window.location.href = '/dashboard'
    }, 1000)
  } catch (error) {
    message.value = '登录失败: ' + (error.response?.data?.detail || error.message)
    isError.value = true
  } finally {
    loading.value = false
  }
}

const testBackend = async () => {
  try {
    const response = await axios.get('http://localhost:8000/health')
    backendStatus.value = '✅ 后端连接正常: ' + JSON.stringify(response.data)
  } catch (error) {
    backendStatus.value = '❌ 后端连接失败: ' + error.message
  }
}
</script>
