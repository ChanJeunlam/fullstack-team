# PRD - 实验室管理系统

## 项目概述

**产品名称**：实验室管理系统

**一句话描述**：一个用于管理实验室设备、预约、使用记录和人员的资源管理系统。

**项目目标**：
- 提高实验室设备利用率
- 规范预约流程，避免冲突
- 记录设备使用情况，便于统计分析
- 实现权限分级管理

## 目标用户

1. **管理员**（admin）
   - 管理所有设备
   - 管理所有用户和权限
   - 查看所有预约和使用记录
   - 审批特殊预约

2. **研究人员**（researcher）
   - 查看和预约设备
   - 管理自己的预约
   - 提交使用记录
   - 查看设备可用性

3. **学生**（student）
   - 查看设备
   - 申请预约（需审批）
   - 查看自己的预约和记录

## 核心功能

### P0（必须实现）

1. **用户管理**
   - 用户注册和登录
   - 角色权限控制（admin > researcher > student）
   - 个人信息管理

2. **设备管理**
   - 设备 CRUD（ADMINS）
   - 设备状态管理（可用/使用中/维护中）
   - 设备分类和标签
   - 设备详情展示

3. **预约管理**
   - 创建预约
   - 时间冲突检测
   - 预约状态（待审批/已批准/已拒绝/进行中/已完成/已取消）
   - 我的预约列表

4. **使用记录**
   - 自动记录使用开始/结束时间
   - 手动补充使用记录
   - 使用时长统计

### P1（重要）

5. **仪表盘**
   - 设备概览（总数/可用/使用中）
   - 今日预约统计
   - 近期使用趋势

6. **审批流程**
   - 管理员审批预约
   - 审批意见记录
   - 通知提醒

7. **统计分析**
   - 设备使用率统计
   - 用户使用排行
   - 时间段分析

### P2（可选）

8. **通知系统**
   - 邮件/站内消息通知
   - 预约提醒

9. **日历视图**
   - 月/周视图查看预约
   - 拖拽调整时间

10. **数据导出**
    - 导出使用记录报表
    - 导出预约数据

## 页面列表和路由结构

```
/                              - 首页/登录页
/dashboard                     - 仪表盘（需登录）
/equipment                     - 设备列表
/equipment/:id                 - 设备详情
/equipment/create              - 创建设备（admin）
/bookings                      - 预约列表
/bookings/create               - 创建预约
/bookings/:id                  - 预约详情
/bookings/mine                 - 我的预约
/records                       - 使用记录
/users                         - 用户列表（admin）
/users/:id                     - 用户详情（admin）
/profile                       - 个人中心
/login                         - 登录页
/register                      - 注册页
```

## 接口大纲

### 认证相关
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/logout` - 用户登出
- `GET /api/auth/me` - 获取当前用户信息

### 设备相关
- `GET /api/equipment` - 获取设备列表（支持筛选、分页）
- `GET /api/equipment/:id` - 获取设备详情
- `POST /api/equipment` - 创建设备（admin）
- `PUT /api/equipment/:id` - 更新设备（admin）
- `DELETE /api/equipment/:id` - 删除设备（admin）
- `PATCH /api/equipment/:id/status` - 更新设备状态（admin）
- `GET /api/equipment/:id/availability` - 查询设备可用时段

### 预约相关
- `GET /api/bookings` - 获取预约列表（支持筛选、分页）
- `GET /api/bookings/:id` - 获取预约详情
- `POST /api/bookings` - 创建预约
- `PUT /api/bookings/:id` - 更新预约
- `DELETE /api/bookings/:id` - 取消预约
- `GET /api/bookings/mine`` - 获取我的预约
- `POST /api/bookings/:id/approve` - 审批预约（admin）
- `POST /api/bookings/:id/reject` - 拒绝预约（admin）
- `POST /api/bookings/:id/start`` - 开始使用
- `POST /api/bookings/:id/end` - 结束使用

### 使用记录相关
- `GET /api/records` - 获取使用记录（支持筛选、分页）
- `GET /api/records/:id` - 获取记录详情
- `POST /api/records` - 手动添加记录
- `GET /api/records/stats` - 使用统计

### 用户相关
- `GET /api/users` - 获取用户列表（admin）
- `GET /api/users/:id` - 获取用户详情
- `PUT /api/users/:id` - 更新用户信息（admin/本人）
- `PATCH /api/users/:id/role` - 更新用户角色（admin）

### 统计相关
- `GET /api/stats/overview` - 概览统计
- `GET /api/stats/equipment-usage` - 设备使用率
- `GET /api/stats/user-ranking` - 用户使用排行

## 数据模型（概要）

### Equipment（设备）
- id, name, type, description, status, category, tags, location, created_at, updated_at

### User（用户）
- id, username, email, password_hash, role, full_name, phone, created_at, updated_at

### Booking（预约）
- id, user_id, equipment_id, start_time, end_time, purpose, status, created_at, updated_at

### Record（使用记录）
- id, booking_id, user_id, equipment_id, start_time, end_time, actual_duration, notes, created_at

## 优先级分类

**P0 - MVP 核心功能（第一周）**
- 用户认证和权限
- 设备管理基础 CRUD
- 预约创建和冲突检测
- 基础使用记录

**P1 - 增强功能（第二周）**
- 仪表盘和统计
- 审批流程
- 详细的预约管理

**P2 - 优化功能（后续迭代）**
- 通知系统
- 日历视图
- 数据导出和高级分析

---

*此文件由 pm agent 维护*
*版本：v1.0*
*最后更新：2026-03-05*
