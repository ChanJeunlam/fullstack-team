<template>
  <el-container v-if="isAuthenticated" class="app-container">
    <el-aside width="200px" class="sidebar">
      <div class="logo">实验室管理</div>
      <el-menu
        :default-active="currentRoute"
        router
        background-color="#2563EB"
        text-color="#ffffff"
        active-text-color="#ffffff"
      >
        <el-menu-item index="/dashboard">
          <el-icon><HomeFilled /></el-icon>
          <span>仪表盘</span>
        </el-menu-item>
        <el-menu-item index="/equipment">
          <el-icon><List /></el-icon>
          <span>设备管理</span>
        </el-menu-item>
        <el-menu-item index="/bookings/mine">
          <el-icon><Calendar /></el-icon>
          <span>我的预约</span>
        </el-menu-item>
        <el-menu-item index="/bookings/create">
          <el-icon><Plus /></el-icon>
          <span>创建预约</span>
        </el-menu-item>
        <el-menu-item index="/profile">
          <el-icon><User /></el-icon>
          <span>个人中心</span>
        </el-menu-item>
        <el-menu-item @click="logout">
          <el-icon><SwitchButton /></el-icon>
          <span>退出登录</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="header">
        <div class="header-title">{{ pageTitle }}</div>
        <div class="user-info">
          <el-tag type="success">{{ userStore.user?.full_name || userStore.user?.username }}</el-tag>
          <el-tag>{{ roleLabel }}</el-tag>
        </div>
      </el-header>
      <el-main class="main-content">
        <router-view />
      </el-main>
    </el-container>
  </el-container>

  <div v-else>
    <router-view />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from './stores/user'
import {
  ElMessage
} from 'element-plus'
import {
  HomeFilled, List, Calendar, Plus, User, SwitchButton
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const isAuthenticated = computed(() => userStore.token)
const currentRoute = computed(() => route.path)

const pageTitle = computed(() => {
  const titles = {
    '/dashboard': '仪表盘',
    '/equipment': '设备管理',
    '/bookings/mine': '我的预约',
    '/bookings/create': '创建预约',
    '/profile': '个人中心'
  }
  return titles[route.path] || '实验室管理系统'
})

const roleLabel = computed(() => {
  const roleMap = {
    admin: '管理员',
    researcher: '研究员',
    student: '学生'
  }
  return roleMap[userStore.user?.role] || ''
})

const logout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}
</script>

<style scoped>
.app-container {
  height: 100vh;
}

.sidebar {
  background-color: #2563EB;
}

.logo {
  padding: 20px;
  color: white;
  font-size: 18px;
  font-weight: bold;
  text-align: center;
}

.header {
  background-color: white;
  border-bottom: 1px solid #E5E7EB;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.header-title {
  font-size: 18px;
  font-weight: 500;
}

.user-info {
  display: flex;
  gap: 10px;
}

.main-content {
  background-color: #F9FAFB;
}
</style>
