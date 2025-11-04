# -*- coding: utf-8 -*-
# =============================================================================
# Motion Control Tests
# =============================================================================

from whalesbot import *

def _fabs(n):
    """自定义绝对值函数，以避免依赖 math 库"""
    if n < 0:
        return -n
    return n

def run_acceleration_test():
    """
    在屏幕上可视化梯形加减速曲线，用于验证算法。
    """
    # --- 模拟参数 ---
    target_distance = 100.0  # 模拟的总距离 (使用浮点数以提高精度)
    max_speed = 80.0         # 模拟的最大速度
    min_speed = 20.0         # 模拟的最小启动/停止速度

    # --- 梯形加减速参数 ---
    acceleration_distance = target_distance * 0.4  # 40% 的路程用于加速
    deceleration_start = target_distance * 0.6   # 60% 的路程开始减速

    # --- 模拟循环 ---
    current_pos = 0.0
    while current_pos <= target_distance:
        motor_speed = 0.0

        # 加速阶段
        if current_pos < acceleration_distance:
            motor_speed = min_speed + ((max_speed - min_speed) * (current_pos / acceleration_distance))
        # 匀速阶段
        elif current_pos < deceleration_start:
            motor_speed = max_speed
        # 减速阶段
        else:
            # 避免除以零的边界情况
            decel_path = target_distance - deceleration_start
            if decel_path > 0:
                motor_speed = max_speed - ((max_speed - min_speed) * ((current_pos - deceleration_start) / decel_path))

        # 确保速度不低于最低速度 (特别是在减速末段)
        if motor_speed < min_speed:
            motor_speed = min_speed

        # 在屏幕上显示结果
        # 使用 int() 来取整以便显示
        show(3, "Pos: " + str(int(current_pos)))
        show(4, "Spd: " + str(int(motor_speed)))

        # 增加延迟，使人类可以观察到变化
        wait(0.05)

        # 更新模拟位置
        current_pos += 1

    # 测试结束，显示最终状态并等待
    show(3, "Pos: " + str(int(target_distance)))
    show(4, "Spd: " + str(int(min_speed)))
    show(6, "   Test Done!   ")
    wait(3)
