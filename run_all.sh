#!/bin/bash
# 运行所有Spark作业的脚本

echo "=========================================="
echo "IoT设备大数据平台 - 数据处理流程"
echo "=========================================="

# 设置工作目录
cd "$(dirname "$0")"

# 检查Spark环境
if ! command -v spark-submit &> /dev/null; then
    echo "错误: 未找到Spark，请确保Spark已安装并配置在PATH中"
    echo "提示: 检查 /opt/soft/spark 是否存在"
    exit 1
fi

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3"
    exit 1
fi

echo ""
echo "步骤 1/3: 数据清洗和预处理..."
python3 spark_jobs/data_processor.py

if [ $? -ne 0 ]; then
    echo "错误: 数据预处理失败"
    exit 1
fi

echo ""
echo "步骤 2/3: 数据分析和统计..."
python3 spark_jobs/data_analyzer.py

if [ $? -ne 0 ]; then
    echo "错误: 数据分析失败"
    exit 1
fi

echo ""
echo "步骤 3/3: 异常检测..."
python3 spark_jobs/alarm_detector.py

if [ $? -ne 0 ]; then
    echo "错误: 异常检测失败"
    exit 1
fi

echo ""
echo "=========================================="
echo "所有数据处理完成！"
echo "=========================================="
echo ""
echo "结果文件位置:"
echo "  - 分析结果: output/results/analysis_results.json"
echo "  - 异常结果: output/results/alarm_results.json"
echo ""
echo "现在可以启动Web服务:"
echo "  cd web_app && python3 app.py"
echo ""

