#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
直接运行CSV时间更新脚本
"""

import sys
import os

# 添加当前目录到路径
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

# 导入并运行更新脚本
from update_csv_dates import update_sensor_csv_dates, update_plc_csv_dates

if __name__ == '__main__':
    print("=" * 60)
    print("CSV数据文件时间更新工具")
    print("将时间更新为2025年1月到12月")
    print("=" * 60)
    
    # 文件路径
    data_dir = os.path.join(script_dir, 'data')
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
        
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # 清理临时文件
        if os.path.exists(sensor_temp):
            os.remove(sensor_temp)
        if os.path.exists(plc_temp):
            os.remove(plc_temp)

