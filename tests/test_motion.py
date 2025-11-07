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

def _smoothstep(p):
    """
    实现 Smoothstep S-Curve 插值。
    该函数仅使用基本的乘法和加法，非常适合在微控制器上稳定运行。
    公式: f(p) = p*p * (3 - 2*p)
    """
    # 确保 p 在 [0, 1] 区间内
    if p < 0.0:
        p = 0.0
    if p > 1.0:
        p = 1.0

    # 为了确保在目标编译器上浮点数计算的稳定性，
    # 我们将表达式拆分为多个步骤。
    p2 = p * p
    p_factor = 3.0 - (2.0 * p)
    return p2 * p_factor



def _update_dashboard(pos, spd, encA, encB, encC, encD, is_done):
      """
      统一更新仪表盘显示。
      is_done: 如果为 True，则显示 "Test Done!" 信息。
      """
      if is_done:
          show(3, "Pos: %d\\nSpd: %d\\nA:%d B:%d\\nC:%d D:%d\\n\\n   Test Done!   ", int(pos), int(spd), int(encA), int(encB), int(encC), int(encD))
      else:
          show(3, "Pos: %d\\nSpd: %d\\nA:%d B:%d\\nC:%d D:%d", int(pos), int(spd), int(encA), int(encB), int(encC), int(encD))

def run_acceleration_test():
    """
    在硬件上运行梯形加减速曲线测试，验证电机驱动。
    """
    # --- 测试参数 (可在此处修改) ---
    TICKS_PER_CM = 46.7      # 从 src/config.py 获取的转换因子
    target_distance_cm = 200.0  # <<< 在这里修改目标距离 (厘米)
    max_speed = 100.0            # 最大速度
    min_speed = 20.0            # 最小启动/停止速度
    # =========================================================================

    # --- 参数计算 (模仿 src/motion_control.py 的写法) ---
    target_encoder_ticks = (target_distance_cm * TICKS_PER_CM)

    # --- 梯形加减速参数 ---
    # 直接使用硬编码的比例，以避免之前遇到的编译器类型推断问题
    acceleration_distance = target_encoder_ticks * 0.4  # 加速段占前 40%
    deceleration_start = target_encoder_ticks * 0.6   # 从 60% 的位置开始减速

    # --- 测试开始前，显示参数并延时 ---
    show(2, "Target: %d cm\\nTicks: %d\\nMaxSpd: %d MinSpd: %d", int(target_distance_cm), int(target_encoder_ticks), int(max_speed), int(min_speed))
    wait(3)

    # --- 电机初始化 ---
    reset_motor_encoder(A)
    reverse_motor(B)
    reset_motor_encoder(B)
    wait(0.1) # 等待硬件响应

    # --- 硬件驱动循环 (模仿 src/motion_control.py 的写法) ---
    while (target_encoder_ticks > _fabs(int(motor_encoder(A)))):
        # 从编码器读取当前位置
        current_pos = _fabs(int(motor_encoder(A)))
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
            decel_path = target_encoder_ticks - deceleration_start
            if decel_path > 0:
                motor_speed = max_speed - ((max_speed - min_speed) * ((current_pos - deceleration_start) / decel_path))

        # 确保速度不低于最低速度 (特别是在减速末段)
        if motor_speed < min_speed:
            motor_speed = min_speed

        # 使用仪表盘函数更新显示
        _update_dashboard(current_pos, motor_speed, motor_encoder(A), motor_encoder(B), motor_encoder(C), motor_encoder(D), False)

        # *** 驱动电机 ***
        set_motor(A, motor_speed)
        set_motor(B, motor_speed)

        # 循环延迟
        wait(0.01)

    # --- 测试结束，清理 ---
    # 记录最终的编码器值
    final_encoder_A = motor_encoder(A)
    final_encoder_B = motor_encoder(B)
    final_encoder_C = motor_encoder(C)
    final_encoder_D = motor_encoder(D)
    stop_move()
    reverse_motor(B) # 恢复电机方向

    # 计算最终位置，与循环内的逻辑保持一致
    final_pos = _fabs(int(final_encoder_A))

    # 使用仪表盘函数显示最终状态
    _update_dashboard(final_pos, 0, final_encoder_A, final_encoder_B, final_encoder_C, final_encoder_D, True)
    wait(3)

def run_encoder_display_test():
    """
    实时显示所有四个电机编码器的值，直到用户按下Enter键退出。
    """
    show(1, " Encoder Watcher")
    show(3, " Press ENTER")
    show(4, "   to exit.")

    # 等待按键释放，防止进入测试的按键立即触发退出
    while(button_pressed(key_enter)):
        wait(0.05)

    # 循环显示，直到Enter键被按下
    while not button_pressed(key_enter):
        # 使用 \n 尝试在一个 show 调用中显示多行
        show(5, "A:%d B:%d\nC:%d D:%d", int(motor_encoder(A)), int(motor_encoder(B)), int(motor_encoder(C)), int(motor_encoder(D)))
        wait(0.05)

    # 清理屏幕
    show(1, "")
    show(3, "")
    show(4, "")
    show(5, "")
    show(6, "")

    # 等待按键释放，防止重复触发
    while button_pressed(key_enter):
        wait(0.05)

def run_scurve_test():
    """
    运行S型曲线加减速测试，实现更平滑的电机启停。
    """
    # --- S-Curve 测试参数 ---
    TICKS_PER_CM = 46.7
    target_distance_cm = 150.0
    max_speed = 100.0
    min_speed = 15.0
    # =========================================================================

    target_encoder_ticks = (target_distance_cm * TICKS_PER_CM)

    # --- S型曲线参数 ---
    # 使用 Smoothstep 算法，将加速段和减速段的速度曲线平滑为S型。
    acceleration_distance = target_encoder_ticks * 0.1  # 加速段占前 40%
    deceleration_start = target_encoder_ticks * 0.7   # 从 60% 的位置开始减速

    show(2, "S-Curve Test\\nTarget: %d cm\\nTicks: %d", int(target_distance_cm), int(target_encoder_ticks))
    wait(3)

    # --- 电机初始化 ---
    reset_motor_encoder(A)
    reverse_motor(B)
    reset_motor_encoder(B)
    wait(0.1)

    # --- 硬件驱动循环 ---
    while (target_encoder_ticks > _fabs(int(motor_encoder(A)))):
        current_pos = _fabs(int(motor_encoder(A)))
        motor_speed = 0.0
        progress = 0.0
        speed_factor = 0.0

        # 加速阶段 (Smoothstep S-Curve)
        if current_pos < acceleration_distance:
            progress = (current_pos * 1.0) / acceleration_distance
            speed_factor = _smoothstep(progress)
            motor_speed = min_speed + (max_speed - min_speed) * speed_factor

        # 匀速阶段
        elif current_pos < deceleration_start:
            motor_speed = max_speed

        # 减速阶段 (Smoothstep S-Curve)
        else:
            decel_path = target_encoder_ticks - deceleration_start
            if decel_path > 0:
                progress = ((current_pos - deceleration_start) * 1.0) / decel_path
                # 在减速阶段，我们反转插值因子
                speed_factor = 1.0 - _smoothstep(progress)
                motor_speed = min_speed + (max_speed - min_speed) * speed_factor

        # 确保速度不低于最低值
        if motor_speed < min_speed:
            motor_speed = min_speed
        if motor_speed > max_speed:
            motor_speed = max_speed

        # 使用仪表盘函数更新显示
        _update_dashboard(current_pos, motor_speed, motor_encoder(A), motor_encoder(B), motor_encoder(C), motor_encoder(D), False)

        set_motor(A, motor_speed)
        set_motor(B, motor_speed)
        wait(0.1)

    # --- 测试结束，清理 ---
    stop_move()
    reverse_motor(B)

    final_pos = _fabs(int(motor_encoder(A)))
    _update_dashboard(final_pos, 0, motor_encoder(A), motor_encoder(B), motor_encoder(C), motor_encoder(D), True)
    wait(3)
