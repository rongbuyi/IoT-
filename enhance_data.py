"""
增强CSV数据脚本
为数据添加更多起伏，使可视化图表更美观
"""

import csv
import random
import os
from datetime import datetime, timedelta

def enhance_sensor_data(input_file, output_file):
    """增强传感器数据，添加更多起伏"""
    print(f"正在处理传感器数据: {input_file}")
    
    with open(input_file, 'r', encoding='utf-8') as f_in, \
         open(output_file, 'w', encoding='utf-8', newline='') as f_out:
        
        reader = csv.reader(f_in)
        writer = csv.writer(f_out)
        
        line_count = 0
        base_temp = 35.0
        base_pressure = 0.5
        base_vibration = 0.0
        
        for row in reader:
            # 处理空行 - 保留原始空行
            if not row or len(row) == 0 or (len(row) == 1 and not row[0].strip()):
                f_out.write('\n')  # 直接写入换行符保持格式
                continue
            
            # 处理注释行 - 保留原始注释
            first_col = row[0].strip() if row[0] else ''
            if first_col.startswith('#'):
                # 注释行原样写入
                writer.writerow(row)
                continue
            
            # 处理数据行 - 检查是否有足够的列
            if len(row) < 9:
                # 如果列数不够，可能是格式错误，跳过或写入空行
                f_out.write('\n')
                continue
            
            line_count += 1
            
            # 解析数据
            device_id = row[0]
            timestamp = row[1]
            temp = float(row[2])
            pressure = float(row[3])
            speed = float(row[4])
            voltage = float(row[5])
            current = float(row[6])
            vibration = float(row[7])
            status = row[8]
            
            # 根据设备类型和状态添加起伏
            device_type = device_id[:3]
            
            # 温度起伏：根据时间和设备类型
            hour = int(timestamp.split()[1].split(':')[0])
            day_variation = 5 * (1 + 0.3 * random.random())  # 白天温度更高
            if 8 <= hour <= 18:
                temp = base_temp + day_variation + random.uniform(-2, 8)
            else:
                temp = base_temp + random.uniform(-3, 3)
            
            # 根据设备类型调整
            if device_type == 'CNC':
                temp += random.uniform(5, 15)  # CNC设备温度较高
            elif device_type == 'INJ':
                temp += random.uniform(10, 25)  # 注塑机温度更高
            elif device_type == 'ROB':
                temp += random.uniform(0, 10)
            elif device_type == 'LAS':
                temp += random.uniform(15, 30)  # 激光切割温度最高
            
            # 压力起伏：根据状态
            if status == 'RUNNING':
                pressure = 0.5 + random.uniform(0.2, 0.8)
            elif status == 'IDLE':
                pressure = 0.5 + random.uniform(-0.1, 0.1)
            elif status == 'ALARM':
                pressure = 0.5 + random.uniform(0.5, 1.0)  # 报警时压力异常
            else:
                pressure = 0.5 + random.uniform(-0.2, 0.2)
            
            # 振动起伏：运行中振动更大
            if status == 'RUNNING':
                vibration = random.uniform(0.5, 5.0)
            elif status == 'ALARM':
                vibration = random.uniform(5.0, 10.0)  # 报警时振动异常
            else:
                vibration = random.uniform(0.0, 0.5)
            
            # 电流起伏：运行中电流更大
            if status == 'RUNNING':
                current = random.uniform(5.0, 30.0)
            elif status == 'IDLE':
                current = random.uniform(0.0, 2.0)
            else:
                current = random.uniform(0.0, 1.0)
            
            # 速度起伏
            if status == 'RUNNING':
                speed = random.uniform(100, 3000)
            else:
                speed = random.uniform(0, 50)
            
            # 写入增强后的数据
            writer.writerow([
                device_id, timestamp,
                round(temp, 1),
                round(pressure, 2),
                round(speed, 0),
                round(voltage, 1),
                round(current, 1),
                round(vibration, 1),
                status
            ])
            
            # 更新基础值（模拟趋势）
            if line_count % 100 == 0:
                base_temp += random.uniform(-1, 1)
                base_pressure += random.uniform(-0.05, 0.05)
    
    print(f"传感器数据增强完成: {output_file}")


def enhance_plc_data(input_file, output_file):
    """增强PLC数据，添加更多起伏"""
    print(f"正在处理PLC数据: {input_file}")
    
    with open(input_file, 'r', encoding='utf-8') as f_in, \
         open(output_file, 'w', encoding='utf-8', newline='') as f_out:
        
        reader = csv.reader(f_in)
        writer = csv.writer(f_out)
        
        line_count = 0
        base_energy = 12580.5
        base_efficiency = 0.0
        
        for row in reader:
            # 处理空行 - 保留原始空行
            if not row or len(row) == 0 or (len(row) == 1 and not row[0].strip()):
                f_out.write('\n')  # 直接写入换行符保持格式
                continue
            
            # 处理注释行 - 保留原始注释
            first_col = row[0].strip() if row[0] else ''
            if first_col.startswith('#'):
                # 注释行原样写入
                writer.writerow(row)
                continue
            
            # 处理数据行 - 检查是否有足够的列
            if len(row) < 12:
                # 如果列数不够，可能是格式错误，跳过或写入空行
                f_out.write('\n')
                continue
            
            line_count += 1
            
            # 解析数据
            device_id = row[0]
            timestamp = row[1]
            plc_status = row[2]
            alarm_code = int(row[3])
            feed_rate = float(row[4])
            pos_x = float(row[5])
            pos_y = float(row[6])
            pos_z = float(row[7])
            tool_num = int(row[8])
            spindle_load = float(row[9])
            energy_consumption = float(row[10])
            energy_efficiency = float(row[11])
            
            # 能耗递增（累计值）
            if plc_status == 'RUNNING':
                base_energy += random.uniform(0.1, 0.5)
                base_efficiency = random.uniform(60, 95)  # 运行中能效高
            elif plc_status == 'IDLE':
                base_energy += random.uniform(0.01, 0.1)
                base_efficiency = random.uniform(0, 20)  # 待机能效低
            else:
                base_energy += random.uniform(0.0, 0.05)
                base_efficiency = random.uniform(0, 10)
            
            # 进给率起伏
            if plc_status == 'RUNNING':
                feed_rate = random.uniform(100, 500)
            else:
                feed_rate = random.uniform(0, 50)
            
            # 主轴负载起伏
            if plc_status == 'RUNNING':
                spindle_load = random.uniform(30, 90)
            else:
                spindle_load = random.uniform(0, 10)
            
            # 位置数据起伏（运行中位置变化）
            if plc_status == 'RUNNING':
                pos_x = random.uniform(0, 1000)
                pos_y = random.uniform(0, 1000)
                pos_z = random.uniform(0, 500)
            else:
                pos_x = random.uniform(0, 100)
                pos_y = random.uniform(0, 100)
                pos_z = random.uniform(0, 50)
            
            # 告警代码：偶尔出现告警
            if random.random() < 0.02:  # 2%概率出现告警
                alarm_code = random.randint(1, 9)
            else:
                alarm_code = 0
            
            # 写入增强后的数据
            writer.writerow([
                device_id, timestamp, plc_status, alarm_code,
                round(feed_rate, 1),
                round(pos_x, 1), round(pos_y, 1), round(pos_z, 1),
                tool_num,
                round(spindle_load, 1),
                round(base_energy, 1),
                round(base_efficiency, 1)
            ])
    
    print(f"PLC数据增强完成: {output_file}")


def main():
    """主函数"""
    data_dir = "data"
    
    # 备份原文件
    sensor_file = f"{data_dir}/device_sensor_8000_test_data.csv"
    plc_file = f"{data_dir}/plc_8000_test_data_with_energy.csv"
    
    sensor_backup = f"{data_dir}/device_sensor_8000_test_data.csv.backup"
    plc_backup = f"{data_dir}/plc_8000_test_data_with_energy.csv.backup"
    
    # 备份原文件
    if os.path.exists(sensor_file) and not os.path.exists(sensor_backup):
        import shutil
        shutil.copy2(sensor_file, sensor_backup)
        print(f"已备份传感器数据: {sensor_backup}")
    
    if os.path.exists(plc_file) and not os.path.exists(plc_backup):
        import shutil
        shutil.copy2(plc_file, plc_backup)
        print(f"已备份PLC数据: {plc_backup}")
    
    # 增强数据
    enhance_sensor_data(sensor_file, sensor_file)
    enhance_plc_data(plc_file, plc_file)
    
    print("\n数据增强完成！")
    print("提示：请运行 ./run_all.sh 重新处理数据以生成新的分析结果")


if __name__ == "__main__":
    main()

