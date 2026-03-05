#!/bin/bash

echo "🚀 启动实验室管理系统"
echo "===================="

# 清理可能占用端口的进程
echo "🧹 清理端口..."
lsof -ti:8000 | xargs -r kill -9 2>/dev/null
lsof -ti:5173 | xargs -r kill -9 2>/dev/null

# 初始化数据库（如果不存在）
if [ ! -f "backend/lab_management.db" ]; then
    echo "🗄️  初始化数据库..."
    cd backend
    python3 -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
    cd ..
fi

echo ""
echo "🔧 启动后端服务 (端口 8000)..."
cd backend
python3 -c "import uvicorn; uvicorn.run('app.main:app', host='0.0.0.0', port=8000, log_level='error')" &
BACKEND_PID=$!
cd ..

echo "🎨 启动前端服务 (端口 5173)..."
cd frontend
npm run dev > /dev/null 2>&1 &
FRONTEND_PID=$!
cd ..

sleep 2

echo ""
echo "✅ 服务已启动！"
echo "===================="
echo "前端: http://localhost:5173"
echo "后端: http://localhost:8000"
echo "API 文档: http://localhost:8000/docs"
echo ""
echo "请访问前端进行注册和登录"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

# 等待信号
wait $BACKEND_PID $FRONTEND_PID
