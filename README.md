# 实验室管理系统

一个用于管理实验室设备、预约和使用记录的全栈 Web 应用。

## 📋 项目简介

实验室管理系统提供以下功能：

- **设备管理**：查看实验室设备列表、详情和状态
- **预约管理**：预约设备使用时间，系统自动检测冲突
- **使用记录**：记录设备使用情况
- **权限控制**：管理员、研究员、学生三种角色权限
- **实时状态**：设备状态（可用/使用中/维护中）

## 🛠 技术栈

### 后端
- **FastAPI** - 高性能 Web 框架
- **SQLAlchemy** - ORM
- **SQLite** - 数据库
- **JWT** - 用户认证

### 前端
- **Vue 3** - 渐进式框架
- **Vite** - 快速构建工具
- **Element Plus** - UI 组件库
- **Pinia** - 状态管理
- **Vue Router** - 路由
- **Axios** - HTTP 客户端

## 🚀 快速开始

### 前置要求

- Python 3.8+
- Node.js 16+
- npm 或 pnpm

### 方式一：一键启动（推荐）

```bash
cd ~/fullstack-team

# 首次运行：安装依赖并初始化数据库
./start.sh

# 启动开发服务器
./start-dev.sh
```

### 方式二：手动启动

#### 启动后端

```bash
cd ~/fullstack-team/backend

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 启动前端

```bash
cd ~/fullstack-team/frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 方式三：Docker Compose

```bash
cd ~/fullstack-team/deploy
docker-compose up
```

## 🌐 访问地址

服务启动后，访问以下地址：

| 服务 | 地址 | 说明 |
|------|------|------|
| 前端 | http://localhost:5173 | Web 应用界面 |
| 后端 API | http://localhost:8000 | API 服务 |
| API 文档 | http://localhost:8000/docs | Swagger UI |
| API 文档 | http://localhost:8000/redoc | ReDoc |

## 👤 用户角色

| 角色 | 权限 | 说明 |
|------|------|------|
| **管理员** | 全部权限 | 管理所有设备、审批所有预约 |
| **研究员** | 预约自动批准 | 可以直接预约设备，无需审批 |
| **学生** | 预约需审批 | 预约需要管理员批准 |

## 📱 功能说明

### 已实现功能（P0）

- ✅ 用户注册和登录
- ✅ JWT 认证
- ✅ 设备列表和详情
- ✅ 设备状态管理
- ✅ 预约创建（含冲突检测）
- ✅ 我的预约列表
- ✅ 仪表盘（统计数据）
- ✅ 个人中心

### 功能演示

1. **注册账号**
   - 访问 http://localhost:5173/register
   - 填写用户信息并选择角色
   - 研究员或学生角色可直接预约

2. **登录系统**
   - 使用注册的账号登录

3. **查看设备**
   - 进入"设备管理"查看所有实验室设备
   - 筛选状态：可用、使用中、维护中

4. **创建预约**
   - 进入"创建预约"
   - 选择设备、设置时间
   - 提交后系统自动检测冲突

5. **我的预约**
   - 查看所有预约记录
   - 筛选不同状态的预约

## 📂 项目结构

```
fullstack-team/
├── backend/              # FastAPI 后端
│   ├── app/
│   │   ├── main.py         # 应用入口
│   │   ├── database.py     # 数据库配置
│   │   ├── models/         # SQLAlchemy 模型
│   │   │   ├── user.py
│   │   │   ├── equipment.py
│   │   │   └── booking.py
│   │   ├── schemas/        # Pydantic schemas
│   │   │   ├── user.py
│   │   │   ├── equipment.py
│   │   │   └── booking.py
│   │   └── routers/        # API 路由
│   │       ├── auth.py
│   │       ├── equipment.py
│   │       └── bookings.py
│   ├── requirements.txt    # Python 依赖
│   ├── Dockerfile         # Docker 配置
│   └── README.md         # 后端说明
├── frontend/            # Vue 3 前端
│   ├── src/
│   │   ├── main.js          # 应用入口
│   │   ├── App.vue          # 根组件
│   │   ├── views/           # 页面组件
│   │   │   ├── Login.vue
│   │   │   ├── Register.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── Equipment.vue
│   │   │   ├── EquipmentDetail.vue
│   │   │   ├── CreateBooking.vue
│   │   │   ├── MyBookings.vue
│   │   │   └── Profile.vue
│   │   ├── stores/          # Pinia stores
│   │   │   ├── user.js
│   │   │   ├── equipment.js
│   │   │   └── bookings.js
│   │   ├── router/          # Vue Router
│   │   │   └── index.js
│   │   └── api/             # API 封装
│   │       └── index.js
│   ├── package.json       # Node 依赖
│   ├── vite.config.js     # Vite 配置
│   ├── Dockerfile         # Docker 配置
│   └── README.md         # 前端说明
├── docs/                # 文档
│   ├── specs/PRD.md          # 产品需求文档
│   └── design/design-system.md # 设计系统
├── deploy/               # 部署配置
│   └── docker-compose.yml
├── start.sh             # 初始化脚本
├── start-dev.sh         # 开发启动脚本
└── README.md            # 本文件
```

## 🔧 API 端点

### 认证 (Authentication)
- `POST /api/auth/register` - 注册新用户
- `POST /api/auth/login` - 登录并获取 token
- `GET /api/auth/me` - 获取当前用户信息

### 设备 (Equipment)
- `GET /api/equipment/` - 获取设备列表（支持筛选、分页）
- `GET /api/equipment/{id}` - 获取设备详情
- `POST /api/equipment/` - 创建设备（仅管理员）
- `PUT /api/equipment/{id}` - 更新设备（仅管理员）
- `DELETE /api/equipment/{id}` - 删除设备（仅管理员）

### 预约 (Bookings)
- `GET /api/bookings/` - 获取预约列表
- `GET /api/bookings/mine` - 获取我的预约
- `GET /api/bookings/{id}` - 获取预约详情
- `POST /api/bookings/` - 创建预约（自动冲突检测）
- `PUT /api/bookings/{id}` - 更新预约
- `POST /api/bookings/{id}/approve` - 批准预约（仅管理员）
- `POST /api/bookings/{id}/reject` - 拒绝预约（仅管理员）
- `DELETE /api/bookings/{id}` - 取消预约

## 🛡️ 安全特性

- JWT Token 认证
- 密码 bcrypt 加密
- API 权限控制
- 预约时间冲突检测
- CORS 跨域配置

## 🐛 故障排除

### 后端启动失败

**问题**：`ModuleNotFoundError` 或 `ImportError`

**解决**：
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### 前端启动失败

**问题**：依赖安装失败

**解决**：
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### 数据库错误

**问题**：数据库文件不存在

**解决**：
```bash
cd backend
python3 -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
```

### 端口被占用

**问题**：端口 8000 或 5173 已被使用

**解决**：
```bash
# 查找占用端口的进程
lsof -i :8000
lsof -i :5173

# 杀死进程
kill -9 <PID>
```

## 📝 开发团队

这是一个使用 OpenClaw 多 Agent 团队协作开发的项目：

- **pm** - 产品经理：需求分析、PRD
- **design** - UI 设计：设计系统、组件规范
- **fe-vue** - 前端开发：Vue 3 组件和页面
- **be-fastapi** - 后端开发：FastAPI 接口和数据库
- **devops** - 运维：Docker 配置和部署

## 🗺 后续计划

### P1 功能（增强）
- 管理员审批流程界面
- 使用记录自动生成
- 更详细的统计图表
- 设备使用率分析

### P2 功能（优化）
- 通知系统（邮件/站内消息）
- 日历视图
- 数据导出（Excel/PDF）
- 移动端适配

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！
