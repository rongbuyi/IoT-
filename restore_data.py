"""
恢复CSV数据文件
从备份文件恢复原始数据
"""

import shutil
import os
import sys

# 获取脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, "data")

def restore_data():
    """恢复数据文件"""
    sensor_file = os.path.join(data_dir, "device_sensor_8000_test_data.csv")
    plc_file = os.path.join(data_dir, "plc_8000_test_data_with_energy.csv")
    
    sensor_backup = os.path.join(data_dir, "device_sensor_8000_test_data.csv.backup")
    plc_backup = os.path.join(data_dir, "plc_8000_test_data_with_energy.csv.backup")
    
    # 恢复传感器数据
    if os.path.exists(sensor_backup):
        shutil.copy2(sensor_backup, sensor_file)
        print(f"已恢复传感器数据: {sensor_file}")
    else:
        print(f"备份文件不存在: {sensor_backup}")
    
    # 恢复PLC数据
    if os.path.exists(plc_backup):
        shutil.copy2(plc_backup, plc_file)
        print(f"已恢复PLC数据: {plc_file}")
    else:
        print(f"备份文件不存在: {plc_backup}")
    
    print("\n数据恢复完成！")

if __name__ == "__main__":
    restore_data()

