#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
直接修改CSV文件的时间为2025年1月到12月
"""

import csv
import random
from datetime import datetime, timedelta
import os
import shutil

def update_sensor_csv_dates(input_file):
    """更新传感器CSV文件的时间"""
    print(f"正在处理传感器数据文件: {input_file}")
    
    # 创建备份
    backup_file = input_file + '.backup'
    if not os.path.exists(backup_file):
        shutil.copy2(input_file, backup_file)
        print(f"已创建备份文件: {backup_file}")
    
    # 先统计总行数
    total_rows = 0
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            if row and len(row) >= 9 and not (len(row) > 0 and row[0].strip().startswith('#')):
                total_rows += 1
    
    print(f"总数据行数: {total_rows}")
    
    # 计算每个月应该分配的行数
    rows_per_month_count = total_rows // 12
    remainder = total_rows % 12
    
    # 读取所有行
    all_rows = []
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            all_rows.append(row)
    
    # 处理数据行
    rows_processed = 0
    current_month_idx = 0
    months = list(range(1, 13))
    
    for i, row in enumerate(all_rows):
        if not row or len(row) == 0:
            continue
        
        # 保留注释行和空行
        if len(row) > 0 and row[0].strip().startswith('#'):
            continue
        
        # 确保有足够的列
        if len(row) < 9:
            continue
        
        rows_processed += 1
        
        # 计算当前应该使用的月份
        if rows_processed <= (current_month_idx + 1) * rows_per_month_count + min(remainder, current_month_idx + 1):
            month = months[current_month_idx]
        else:
            current_month_idx += 1
            if current_month_idx < len(months):
                month = months[current_month_idx]
            else:
                month = 12
        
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
        timestamp_str = new_timestamp.strftime('%Y-%m-%d %H:%M:%S')
        
        # 更新第二列（时间戳）
        row[1] = timestamp_str
        all_rows[i] = row
        
        if rows_processed % 1000 == 0:
            print(f"已处理 {rows_processed} 行...")
    
    # 写入文件
    with open(input_file, 'w', encoding='utf-8', newline='') as outfile:
        writer = csv.writer(outfile)
        for row in all_rows:
            writer.writerow(row)
    
    print(f"传感器数据处理完成: 处理 {rows_processed} 行")
    return rows_processed


def update_plc_csv_dates(input_file):
    """更新PLC CSV文件的时间"""
    print(f"正在处理PLC数据文件: {input_file}")
    
    # 创建备份
    backup_file = input_file + '.backup'
    if not os.path.exists(backup_file):
        shutil.copy2(input_file, backup_file)
        print(f"已创建备份文件: {backup_file}")
    
    # 先统计总行数
    total_rows = 0
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            if row and len(row) >= 12 and not (len(row) > 0 and row[0].strip().startswith('#')):
                total_rows += 1
    
    print(f"总数据行数: {total_rows}")
    
    # 计算每个月应该分配的行数
    rows_per_month_count = total_rows // 12
    remainder = total_rows % 12
    
    # 读取所有行
    all_rows = []
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        for row in reader:
            all_rows.append(row)
    
    # 处理数据行
    rows_processed = 0
    current_month_idx = 0
    months = list(range(1, 13))
    
    for i, row in enumerate(all_rows):
        if not row or len(row) == 0:
            continue
        
        # 保留注释行和空行
        if len(row) > 0 and row[0].strip().startswith('#'):
            continue
        
        # 确保有足够的列
        if len(row) < 12:
            continue
        
        rows_processed += 1
        
        # 计算当前应该使用的月份
        if rows_processed <= (current_month_idx + 1) * rows_per_month_count + min(remainder, current_month_idx + 1):
            month = months[current_month_idx]
        else:
            current_month_idx += 1
            if current_month_idx < len(months):
                month = months[current_month_idx]
            else:
                month = 12
        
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
        timestamp_str = new_timestamp.strftime('%Y-%m-%d %H:%M:%S')
        
        # 更新第二列（时间戳）
        row[1] = timestamp_str
        all_rows[i] = row
        
        if rows_processed % 1000 == 0:
            print(f"已处理 {rows_processed} 行...")
    
    # 写入文件
    with open(input_file, 'w', encoding='utf-8', newline='') as outfile:
        writer = csv.writer(outfile)
        for row in all_rows:
            writer.writerow(row)
    
    print(f"PLC数据处理完成: 处理 {rows_processed} 行")
    return rows_processed


if __name__ == '__main__':
    print("=" * 60)
    print("CSV数据文件时间更新工具")
    print("将时间更新为2025年1月到12月")
    print("=" * 60)
    
    # 获取脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, 'data')
    sensor_file = os.path.join(data_dir, 'device_sensor_8000_test_data.csv')
    plc_file = os.path.join(data_dir, 'plc_8000_test_data_with_energy.csv')
    
    try:
        # 更新传感器数据
        if os.path.exists(sensor_file):
            sensor_count = update_sensor_csv_dates(sensor_file)
            print(f"✓ 传感器数据文件已更新: {sensor_count} 条记录")
        else:
            print(f"✗ 传感器数据文件不存在: {sensor_file}")
        
        # 更新PLC数据
        if os.path.exists(plc_file):
            plc_count = update_plc_csv_dates(plc_file)
            print(f"✓ PLC数据文件已更新: {plc_count} 条记录")
        else:
            print(f"✗ PLC数据文件不存在: {plc_file}")
        
        print("=" * 60)
        print("时间更新完成！")
        print("=" * 60)
        print("\n提示：")
        print("1. 原文件已备份为 .backup 文件")
        print("2. 请重新运行数据处理脚本生成新的分析结果")
        print("3. 运行命令: cd iot-platform")
        print("            python spark_jobs/data_processor.py")
        print("            python spark_jobs/data_analyzer.py")
        print("            python spark_jobs/alarm_detector.py")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()

