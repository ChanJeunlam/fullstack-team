#!/bin/bash

echo "🚀 启动实验室管理系统"
echo "===================="
echo ""

# 检查后端依赖
echo "📦 检查后端依赖..."
cd backend
if [ ! -d "venv" ]; then
    echo "创建 Python 虚拟环境..."
    python3 -m venv venv
fi

echo "安装后端依赖..."
source venv/bin/activate
pip install -q -r requirements.txt
deactivate

# 初始化数据库
echo "🗄️  初始化数据库..."
source venv/bin/activate
python3 -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
deactivate

echo ""

# 检查前端依赖
echo "📦 检查前端依赖..."
cd ../frontend
if [ ! -d "node_modules" ]; then
    echo "安装前端依赖..."
    npm install
fi

echo ""
echo "✅ 准备完成！"
echo ""
echo "🔧 启动方式："
echo "1. 使用脚本启动（推荐）："
echo "   ./start-dev.sh"
echo ""
echo "2. 手动启动："
echo "   后端: cd backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000"
echo "   前端: cd frontend && npm run dev"
echo ""
echo "3. 使用 Docker Compose:"
echo "   cd deploy && docker-compose up"
echo ""
