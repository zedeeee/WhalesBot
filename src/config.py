# -*- coding: utf-8 -*-
# =============================================================================
# Configuration Constants & PID Parameters
# =============================================================================

"""
本文件存储了机器人的所有配置、校准和PID参数。
"""

import math

# PID Gains
# 用于电机同步的比例增益
sync_kp_gain = 0.35  # var_KP
# 用于基于PID的电机同步的比例增益
pid_sync_kp = 0.13  # var_e8bdaee5908ce6ada55f4b70
# 用于基于PID的电机同步的积分增益
pid_sync_ki = 0.01  # var_e8bdaee5908ce6ada55f4b69

# Sensor Thresholds
# 用于巡线检测的灰度传感器阈值
grayscale_threshold = 2200  # var_e781b0e5baa6e580bc

# Conversion Factors (转换因子)
# 距离：厘米到电机编码器滴答数的转换因子
ticks_per_cm_dist = 4.52  # var_314d4de7bc96e7a081e580bc
# 电机控制：厘米到电机编码器滴答数的转换因子
ticks_per_cm_motor = 4.45  # var_316d6de7bc96e7a081e580bc
# 原地转弯的转换因子 (滴答数/度)
ticks_per_degree_in_place = 6.45  # var_e58e9fe59cb0e8bdace8bdace5bcaf31c2b0e7bc96e7a081e580bc
# 圆弧转弯的转换因子 (滴答数/度)
ticks_per_degree_curved = 12.8  # var_e59c86e8a784e8bdace8bdace5bcaf31c2b0e7bc96e7a081e580bc

# Robot Physical Properties (机器人物理属性)
# 轮距（毫米）
wheelbase_mm = 170  # var_e8bdaee8b79d

# Calculated Conversion Factor for Turning (计算得出的转弯转换因子)
# 这个值基于轮距计算得出
ticks_per_degree = (ticks_per_cm_motor * ((wheelbase_mm * math.pi) / 360))  # var_e8bdace5bcaf31e5baa6e7bc96e7a081e580bc

# Compensation Factors (补偿因子)
# 用于补偿轮子打滑的因子
slip_compensation_factor = 0.01  # var_e6af8fe6afabe7b1b3e68d9fe88097e580bc
