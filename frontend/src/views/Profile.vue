<template>
  <div class="profile">
    <el-page-header @back="$router.back()" content="个人中心" />

    <el-card style="margin-top: 20px">
      <el-descriptions :column="1" border>
        <el-descriptions-item label="用户名">{{ userStore.user?.username }}</el-descriptions-item>
        <el-descriptions-item label="邮箱">{{ userStore.user?.email }}</el-descriptions-item>
        <el-descriptions-item label="姓名">{{ userStore.user?.full_name || '未设置' }}</el-descriptions-item>
        <el-descriptions-item label="角色">
          <el-tag>{{ roleLabel }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="手机">{{ userStore.user?.phone || '未设置' }}</el-descriptions-item>
      </el-descriptions>
    </el-card>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useUserStore } from '../stores/user'

const userStore = useUserStore()

const roleLabel = computed(() => {
  const labels = {
    admin: '管理员',
    researcher: '研究员',
    student: '学生'
  }
  return labels[userStore.user?.role] || ''
})
</script>

<style scoped>
.profile {
  padding: 20px;
}
</style>
