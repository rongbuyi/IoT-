#!/bin/bash
# 部署脚本 - 在CentOS 7虚拟机上运行

echo "=========================================="
echo "IoT设备大数据平台 - 部署脚本"
echo "=========================================="

# 检查是否为root用户
if [ "$EUID" -ne 0 ]; then 
    echo "请使用root用户运行此脚本"
    exit 1
fi

# 设置Spark环境变量（如果Spark安装在/opt/soft/spark）
if [ -d "/opt/soft/spark" ]; then
    export SPARK_HOME=/opt/soft/spark
    export PATH=$SPARK_HOME/bin:$PATH
    export PYTHONPATH=$SPARK_HOME/python:$SPARK_HOME/python/lib/py4j-0.10.9.7-src.zip:$PYTHONPATH
    echo "已设置Spark环境变量: $SPARK_HOME"
else
    echo "警告: 未找到 /opt/soft/spark，请手动设置Spark环境"
fi

# 检查并安装Python依赖
echo ""
echo "检查Python依赖..."
if command -v pip3 &> /dev/null; then
    echo "安装Python依赖包..."
    pip3 install -r requirements.txt
else
    echo "警告: 未找到pip3，请手动安装依赖: pip3 install -r requirements.txt"
fi

# 创建输出目录
echo ""
echo "创建输出目录..."
mkdir -p output/results

# 设置执行权限
chmod +x run_all.sh

echo ""
echo "=========================================="
echo "部署完成！"
echo "=========================================="
echo ""
echo "下一步:"
echo "1. 运行数据处理: ./run_all.sh"
echo "2. 启动Web服务: cd web_app && python3 app.py"
echo ""

