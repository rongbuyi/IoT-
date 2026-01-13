#!/bin/bash
# 启动Web服务的脚本

echo "=========================================="
echo "启动IoT设备大数据平台 Web服务"
echo "=========================================="

cd "$(dirname "$0")/web_app"

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3"
    exit 1
fi

# 检查依赖
if ! python3 -c "import flask" 2>/dev/null; then
    echo "警告: Flask未安装，正在安装依赖..."
    pip3 install -r ../requirements.txt
fi

# 启动服务
echo ""
echo "Web服务启动中..."
echo "访问地址: http://0.0.0.0:5000"
echo "按 Ctrl+C 停止服务"
echo ""

python3 app.py

