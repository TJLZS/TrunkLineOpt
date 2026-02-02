# 文件路径: TrunkLineOpt/main.py

import pandas as pd
import json
from models import TrunkVehicle, TrunkOrder, Dimensions
from input_builder import VroomInputBuilder
from output_parser import PlanParser
from solver_service import OrToolsSolver

def clean_skills(skill_str):
    """辅助函数：清理技能字符串 (去除空格、空项)"""
    if pd.isna(skill_str) or str(skill_str).strip() == "":
        return []
    # 1. 按分号分割
    parts = str(skill_str).split(';')
    # 2. 去除前后空格，并过滤掉空字符串
    cleaned = [p.strip() for p in parts if p.strip()]
    return cleaned

def run_demo():
    print(">>> 1. 系统初始化 (数据清洗模式)...")
    builder = VroomInputBuilder()

    # --- 1. 读取车辆文件 ---
    try:
        df_vehicles = pd.read_csv('vehicles.csv')
        print(f"   正在加载车辆... (共 {len(df_vehicles)} 行)")
        
        for index, row in df_vehicles.iterrows():
            # 使用 clean_skills 处理技能
            skills = clean_skills(row.get('skills', ''))
            
            vehicle = TrunkVehicle(
                id=int(row['id']),
                start_location=[float(row['start_x']), float(row['start_y'])],
                end_location=[float(row['start_x']), float(row['start_y'])],
                capacity=Dimensions(int(row['cap_weight']), int(row['cap_volume'])),
                skills=skills
            )
            builder.add_vehicle(vehicle)
            
    except Exception as e:
        print(f"❌ 车辆文件读取失败: {e}")
        return

    # --- 2. 读取订单文件 ---
    try:
        df_orders = pd.read_csv('orders.csv')
        print(f"   正在加载订单... (共 {len(df_orders)} 行)")
        
        for index, row in df_orders.iterrows():
            # 使用 clean_skills 处理技能
            skills_req = clean_skills(row.get('skill_req', ''))
            
            order = TrunkOrder(
                id=int(row['id']),
                pickup_location=[float(row['pick_x']), float(row['pick_y'])],
                delivery_location=[float(row['del_x']), float(row['del_y'])],
                amount=Dimensions(int(row['weight']), int(row['volume'])),
                required_skills=skills_req
            )
            builder.add_order(order)
            
    except Exception as e:
        print(f"❌ 订单文件读取失败: {e}")
        return

    # --- 3. 生成数据并【自检】 ---
    input_json = builder.build()
    
    print("\n========= [数据自检] =========")
    if input_json['vehicles']:
        v1 = input_json['vehicles'][0]
        print(f"🔍 车辆样本 (ID {v1['id']}): 技能={v1['skills']} (类型: {type(v1['skills'])})")
    
    if input_json['shipments']:
        s1 = input_json['shipments'][0]
        print(f"🔍 订单样本 (ID {s1['id']}): 需求={s1['skills']} (类型: {type(s1['skills'])})")
    print("==============================\n")

    # --- 4. 调用算法 ---
    print(f">>> 2. 数据检查完毕。启动计算...")
    
    # 调用求解器 (请确保 solver_service.py 也是最新的)
    real_result = OrToolsSolver.solve(input_json)
    
    # 解析输出
    PlanParser.parse(real_result)

if __name__ == "__main__":
    run_demo()