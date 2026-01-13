#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
修改CSV数据文件的时间为2025年1月到12月
"""

import csv
import random
from datetime import datetime, timedelta
import os

def update_sensor_csv_dates(input_file, output_file):
    """更新传感器CSV文件的时间"""
    print(f"正在处理传感器数据文件: {input_file}")
    
    # 创建备份
    backup_file = input_file + '.backup'
    if not os.path.exists(backup_file):
        import shutil
        shutil.copy2(input_file, backup_file)
        print(f"已创建备份文件: {backup_file}")
    
    # 生成2025年1月到12月的日期范围
    # 将数据平均分配到12个月
    months = list(range(1, 13))  # 1月到12月
    rows_per_month = {}  # 每个月的行数
    
    # 先统计总行数
    total_rows = 0
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            if row and len(row) >= 9 and not (len(row) > 0 and row[0].strip().startswith('#')):
                total_rows += 1
    
    # 计算每个月应该分配的行数
    rows_per_month_count = total_rows // 12
    remainder = total_rows % 12
    
    rows_processed = 0
    rows_written = 0
    current_month_idx = 0
    
    with open(input_file, 'r', encoding='utf-8') as infile, \
         open(output_file, 'w', encoding='utf-8', newline='') as outfile:
        
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        
        for row in reader:
            if not row or len(row) == 0:
                writer.writerow([''])
                continue
            
            # 保留注释行和空行
            if len(row) > 0 and row[0].strip().startswith('#'):
                writer.writerow(row)
                continue
            
            # 确保有足够的列
            if len(row) < 9:
                writer.writerow(row)
                continue
            
            rows_processed += 1
            
            # 计算当前应该使用的月份
            if rows_processed <= (current_month_idx + 1) * rows_per_month_count + min(remainder, current_month_idx + 1):
                month = months[current_month_idx]
            else:
                current_month_idx += 1
                month = months[current_month_idx]
            
            # 生成该月内的时间戳（每天8:00到23:59之间）
            days_in_month = (datetime(2025, month + 1, 1) - datetime(2025, month, 1)).days if month < 12 else 31
            day = random.randint(1, days_in_month)
            hour = random.randint(8, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            
            new_timestamp = datetime(2025, month, day, hour, minute, second)
            
            # 格式化时间戳
            timestamp_str = new_timestamp.strftime('%Y-%m-%d %H:%M:%S')
            
            # 更新第二列（时间戳）
            row[1] = timestamp_str
            
            writer.writerow(row)
            rows_written += 1
            
            if rows_written % 1000 == 0:
                print(f"已处理 {rows_written} 行...")
    
    print(f"传感器数据处理完成: 处理 {rows_processed} 行，写入 {rows_written} 行")
    return rows_written


def update_plc_csv_dates(input_file, output_file):
    """更新PLC CSV文件的时间"""
    print(f"正在处理PLC数据文件: {input_file}")
    
    # 创建备份
    backup_file = input_file + '.backup'
    if not os.path.exists(backup_file):
        import shutil
        shutil.copy2(input_file, backup_file)
        print(f"已创建备份文件: {backup_file}")
    
    # 生成2025年1月到12月的日期范围
    # 将数据平均分配到12个月
    months = list(range(1, 13))  # 1月到12月
    
    # 先统计总行数
    total_rows = 0
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            if row and len(row) >= 12 and not (len(row) > 0 and row[0].strip().startswith('#')):
                total_rows += 1
    
    # 计算每个月应该分配的行数
    rows_per_month_count = total_rows // 12
    remainder = total_rows % 12
    
    rows_processed = 0
    rows_written = 0
    current_month_idx = 0
    
    with open(input_file, 'r', encoding='utf-8') as infile, \
         open(output_file, 'w', encoding='utf-8', newline='') as outfile:
        
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        
        for row in reader:
            if not row or len(row) == 0:
                writer.writerow([''])
                continue
            
            # 保留注释行和空行
            if len(row) > 0 and row[0].strip().startswith('#'):
                writer.writerow(row)
                continue
            
            # 确保有足够的列
            if len(row) < 12:
                writer.writerow(row)
                continue
            
            rows_processed += 1
            
            # 计算当前应该使用的月份
            if rows_processed <= (current_month_idx + 1) * rows_per_month_count + min(remainder, current_month_idx + 1):
                month = months[current_month_idx]
            else:
                current_month_idx += 1
                month = months[current_month_idx]
            
            # 生成该月内的时间戳（每天8:00到23:59之间）
            if month == 12:
                days_in_month = 31
            else:
                days_in_month = (datetime(2025, month + 1, 1) - datetime(2025, month, 1)).days
            day = random.randint(1, days_in_month)
            hour = random.randint(8, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            
            new_timestamp = datetime(2025, month, day, hour, minute, second)
            
            # 格式化时间戳
            timestamp_str = new_timestamp.strftime('%Y-%m-%d %H:%M:%S')
            
            # 更新第二列（时间戳）
            row[1] = timestamp_str
            
            writer.writerow(row)
            rows_written += 1
            
            if rows_written % 1000 == 0:
                print(f"已处理 {rows_written} 行...")
    
    print(f"PLC数据处理完成: 处理 {rows_processed} 行，写入 {rows_written} 行")
    return rows_written


if __name__ == '__main__':
    print("=" * 60)
    print("CSV数据文件时间更新工具")
    print("将时间更新为2025年1月到12月")
    print("=" * 60)
    
    # 文件路径
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    sensor_file = os.path.join(data_dir, 'device_sensor_8000_test_data.csv')
    plc_file = os.path.join(data_dir, 'plc_8000_test_data_with_energy.csv')
    
    # 临时输出文件
    sensor_temp = sensor_file + '.tmp'
    plc_temp = plc_file + '.tmp'
    
    try:
        # 更新传感器数据
        if os.path.exists(sensor_file):
            sensor_count = update_sensor_csv_dates(sensor_file, sensor_temp)
            
            # 替换原文件
            if os.path.exists(sensor_temp):
                os.replace(sensor_temp, sensor_file)
                print(f"✓ 传感器数据文件已更新: {sensor_count} 条记录")
        else:
            print(f"✗ 传感器数据文件不存在: {sensor_file}")
        
        # 更新PLC数据
        if os.path.exists(plc_file):
            plc_count = update_plc_csv_dates(plc_file, plc_temp)
            
            # 替换原文件
            if os.path.exists(plc_temp):
                os.replace(plc_temp, plc_file)
                print(f"✓ PLC数据文件已更新: {plc_count} 条记录")
        else:
            print(f"✗ PLC数据文件不存在: {plc_file}")
        
        print("=" * 60)
        print("时间更新完成！")
        print("=" * 60)
        print("\n提示：")
        print("1. 原文件已备份为 .backup 文件")
        print("2. 请重新运行数据处理脚本生成新的分析结果")
        print("3. 运行命令: cd iot-platform && python spark_jobs/data_processor.py")
        print("            python spark_jobs/data_analyzer.py")
        print("            python spark_jobs/alarm_detector.py")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # 清理临时文件
        if os.path.exists(sensor_temp):
            os.remove(sensor_temp)
        if os.path.exists(plc_temp):
            os.remove(plc_temp)

