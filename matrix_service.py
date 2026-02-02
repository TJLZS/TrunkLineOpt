# 文件路径: TrunkLineOpt/matrix_service.py
import math
from typing import List, Dict

class RoutingEngine:
    @staticmethod
    def calculate_distance(loc1, loc2):
        """简单计算两点距离 (模拟)"""
        dx = loc1[0] - loc2[0]
        dy = loc1[1] - loc2[1]
        # 假设 1度 ≈ 111km
        return math.hypot(dx, dy) * 111