# IoT平台项目

## 项目概述

这是一个基于Python和Spark的物联网（IoT）平台项目，用于处理和分析设备传感器数据和PLC数据，提供实时监控、告警检测、数据分析和可视化功能。

## 目录结构

```
iot-platform/
├── config/             # 配置文件目录
│   └── spark_config.py # Spark配置
├── data/               # 数据目录
│   ├── device_sensor_8000_test_data.csv     # 设备传感器测试数据
│   └── plc_8000_test_data_with_energy.csv   # PLC测试数据（包含能源数据）
├── output/             # 输出目录
│   └── results/        # 处理结果
├── spark_jobs/         # Spark作业目录
│   ├── alarm_detector.py   # 告警检测器
│   ├── data_analyzer.py    # 数据分析器
│   └── data_processor.py   # 数据处理器
├── web_app/            # Web应用目录
│   ├── static/         # 静态资源
│   ├── templates/      # 模板文件
│   └── app.py          # Web应用主文件
├── .gitignore          # Git忽略文件
├── deploy.sh           # 部署脚本
├── requirements.txt    # 依赖项文件
├── start_web.sh        # 启动Web应用的脚本
└── run_all.sh          # 运行所有脚本的脚本
```

## 功能特性

1. **数据处理**：使用Spark处理大规模传感器和PLC数据
2. **实时监控**：实时监控设备状态和传感器数据
3. **告警检测**：自动检测异常数据并生成告警
4. **数据分析**：对设备数据进行深度分析
5. **能源分析**：分析设备能源消耗情况
6. **可视化界面**：提供直观的Web界面展示数据和分析结果

## 技术栈

- **后端**：Python, Flask, Apache Spark
- **前端**：HTML, CSS, JavaScript, Vue.js
- **数据存储**：CSV, Parquet
- **部署**：Shell脚本

## 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行数据处理

```bash
./run_all.sh
```

### 3. 启动Web应用

```bash
./start_web.sh
```

### 4. 访问应用

打开浏览器访问：`http://localhost:5000`

## 数据说明

- **设备传感器数据**：包含设备ID、时间戳、温度、湿度、压力等传感器读数
- **PLC数据**：包含PLC设备状态、能源消耗等信息

## 告警规则

系统会基于以下规则检测告警：
- 温度超出正常范围
- 湿度异常
- 压力异常
- 设备状态异常
- 能源消耗异常

## 项目维护

- 定期更新测试数据
- 优化Spark作业性能
- 扩展Web应用功能
- 改进告警检测算法

## 许可证

本项目采用MIT许可证。