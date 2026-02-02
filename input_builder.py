# 文件路径: TrunkLineOpt/input_builder.py

class VroomInputBuilder:
    def __init__(self):
        self.vehicles = []
        self.shipments = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def add_order(self, order):
        self.shipments.append(order)

    def build(self):
        # 构建符合 VROOM/Solver 格式的 JSON
        data = {
            "vehicles": [],
            "shipments": []
        }

        # 1. 转换车辆
        for v in self.vehicles:
            v_dict = {
                "id": v.id,
                "start": v.start_location,
                "end": v.end_location,
                "capacity": [v.capacity.weight, v.capacity.volume],
                "skills": v.skills
                # 如果有 profile，可以在这里加
            }
            data["vehicles"].append(v_dict)

        # 2. 转换订单 (这里之前漏了 id !)
        for o in self.shipments:
            s_dict = {
                "id": o.id,  # 【关键补丁】必须把 ID 传进去
                "pickup": {
                    "location": o.pickup_location
                },
                "delivery": {
                    "location": o.delivery_location
                },
                "amount": [o.amount.weight, o.amount.volume],
                "skills": o.required_skills
            }
            data["shipments"].append(s_dict)

        return data