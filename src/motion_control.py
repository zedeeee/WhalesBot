# -*- coding: utf-8 -*-
# =============================================================================
# Motion Control Module
# =============================================================================

"""
本模块提供了控制机器人移动的底层API。
包含了基于PID的精确移动、转弯、巡线以及其他基本动作。
"""

from whalesbot import *
from src import config

# =============================================================================
# Custom Math Functions (for compatibility)
# =============================================================================

def _fabs(n):
    """自定义绝对值函数，以避免依赖 math 库"""
    if n < 0:
        return -n
    return n

# =============================================================================
# PID Based Movements
# =============================================================================

def pid_move_distance(distance, speed, min_power):  # _4d465f315f504944e8b5b0e8b79de7a6bb
    """
    使用带梯形加减速曲线的PID控制器，精确移动指定距离。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)
    reverse_motor(B)

    min_move_speed = _fabs(min_power)  # var_e69c80e5b08fe58fafe7a7bbe58aa8e9809fe5baa6
    sync_error = 0  # var_e8bdaee5908ce6ada55fe8afafe5b7ae
    sync_error_cumulative = 0  # var_e8bdaee5908ce6ada55fe8afafe5b7aee7b4afe7a7af

    target_encoder_ticks = ((distance + (distance * config.slip_compensation_factor)) * config.ticks_per_cm_motor)  # var_e5ae9ee99985e680bb456e636f6465

    # 梯形加减速参数
    acceleration_distance = target_encoder_ticks * 0.4 # 40% 的路程用于加速
    deceleration_start = target_encoder_ticks * 0.6  # 60% 的路程开始减速

    while (target_encoder_ticks > _fabs(int(motor_encoder(A)))):
        sync_error = (_fabs(int(motor_encoder(A))) - _fabs(int(motor_encoder(B))))
        sync_error_cumulative += sync_error

        sync_compensation = ((config.pid_sync_kp * sync_error) + (config.pid_sync_ki * sync_error_cumulative))  # var_e8bdaee5908ce6ada55fe8a1a5e581bf

        current_pos = _fabs(int(motor_encoder(A)))
        motor_speed = 0

        # 加速阶段
        if current_pos < acceleration_distance:
            motor_speed = min_move_speed + ((speed - min_move_speed) * (current_pos / acceleration_distance))
        # 匀速阶段
        elif current_pos < deceleration_start:
            motor_speed = speed
        # 减速阶段
        else:
            motor_speed = speed - ((speed - min_move_speed) * ((current_pos - deceleration_start) / (target_encoder_ticks - deceleration_start)))

        # 确保速度不低于最低速度
        if motor_speed < min_move_speed:
            motor_speed = min_move_speed

        if (speed < 0):
            motor_speed = -motor_speed

        if (speed > 0):
            set_motor(A, (motor_speed - sync_compensation))
            set_motor(B, (motor_speed + sync_compensation))
        else:
            set_motor(A, (motor_speed + sync_compensation))
            set_motor(B, (motor_speed - sync_compensation))

        wait(0.01)

    stop_move()
    reverse_motor(B)

def pid_turn_in_place(angle, speed, min_power):  # _4d465f335fe8bda6e58e9fe59cb0e8bdace5bcaf
    """
    使用带梯形加减速曲线的PID控制器，精确原地转弯指定角度。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)

    min_move_speed = _fabs(min_power)  # var_e69c80e5b08fe58fafe7a7bbe58aa8e9809fe5baa6
    sync_error = 0  # var_e8bdaee5908ce6ada55fe8afafe5b7ae
    sync_error_cumulative = 0  # var_e8bdaee5908ce6ada55fe8afafe5b7aee7b4afe7a7af

    target_encoder_ticks = ((angle + (angle * config.slip_compensation_factor)) * config.ticks_per_degree)  # var_e5ae9ee99985e680bb456e636f6465

    # 梯形加减速参数
    acceleration_distance = target_encoder_ticks * 0.4
    deceleration_start = target_encoder_ticks * 0.6

    while (target_encoder_ticks > _fabs(int(motor_encoder(A)))):
        sync_error = (_fabs(int(motor_encoder(A))) - _fabs(int(motor_encoder(B))))
        sync_error_cumulative += sync_error

        sync_compensation = ((config.pid_sync_kp * sync_error) + (config.pid_sync_ki * sync_error_cumulative))  # var_e8bdaee5908ce6ada55fe8a1a5e581bf

        current_pos = _fabs(int(motor_encoder(A)))
        motor_speed = 0

        if current_pos < acceleration_distance:
            motor_speed = min_move_speed + ((speed - min_move_speed) * (current_pos / acceleration_distance))
        elif current_pos < deceleration_start:
            motor_speed = speed
        else:
            motor_speed = speed - ((speed - min_move_speed) * ((current_pos - deceleration_start) / (target_encoder_ticks - deceleration_start)))

        if motor_speed < min_move_speed:
            motor_speed = min_move_speed

        if (speed < 0):
            motor_speed = -motor_speed

        if (speed > 0):
            set_motor(A, (motor_speed - sync_compensation))
            set_motor(B, (motor_speed + sync_compensation))
        else:
            set_motor(A, (motor_speed + sync_compensation))
            set_motor(B, (motor_speed - sync_compensation))

        wait(0.01)

    stop_move()

def pid_move_with_acceleration(distance, speed, min_power):  # _4d465f375f504944e58aa0e9809f5fe4bdbfe794a8e8b79de7a6bb
    """
    使用简化的加减速曲线和PID同步，移动指定距离。
    注意：这个函数现在等同于 pid_move_distance，保留它是为了兼容性。
    """
    pid_move_distance(distance, speed, min_power)

# =============================================================================
# Basic Movements
# =============================================================================

def patrol_line_for_distance(distance, speed):  # _58554e5f335fe5b7a1e7babfe8b79de7a6bb
    """
    沿线巡航指定的距离。
    """
    reset_motor_encoder(A)
    while ((distance * config.ticks_per_cm_motor) > int(motor_encoder(A))):
        patrol_speed(_fabs(speed))
    stop_move()

def move_until_line():  # _K1
    """
    向前移动直到检测到黑线。
    """
    # 注意: 这里的阈值2000是硬编码的，与config中的grayscale_threshold(2200)不同
    while not ((get_single_grayscale(P3) > 2000)):
        move(move_forward, 50)
    move_time(move_forward, 30, 0.3)

def move_straight_synced(distance, speed):  # _K4
    """
    使用简单的P控制器同步双轮，直行指定距离。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)
    reverse_motor(B)

    while not (((int(motor_encoder(A)) == (distance * config.ticks_per_cm_dist)) or (int(motor_encoder(A)) > (distance * config.ticks_per_cm_dist)))):
        sync_error = (_fabs(int(motor_encoder(A))) - _fabs(int(motor_encoder(B))))
        sync_compensation = (sync_error * config.sync_kp_gain)
        set_motor(A, (speed - sync_compensation))
        set_motor(B, (speed + sync_compensation))

    off_motor(MotorAll)
    reverse_motor(B)

def turn_in_place(angle, speed):  # _K6
    """
    原地转弯指定角度。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)

    while not (((_fabs(int(motor_encoder(A))) > (_fabs(angle) * config.ticks_per_degree_in_place)) or (_fabs(int(motor_encoder(A))) == (_fabs(angle) * config.ticks_per_degree_in_place)))):
        if (angle < 0):
            move(move_turnleft, speed)
        if (angle > 0):
            move(move_turnright, speed)

    off_motor(MotorAll)

def turn_curved(angle, speed):  # _K8
    """
    使用单轮进行圆弧转弯。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)

    while not ((((_fabs(int(motor_encoder(A))) > (_fabs(angle) * config.ticks_per_degree_curved)) or (_fabs(int(motor_encoder(A))) == (_fabs(angle) * config.ticks_per_degree_curved))) or ((_fabs(int(motor_encoder(B))) > (_fabs(angle) * config.ticks_per_degree_curved)) or (_fabs(int(motor_encoder(B))) == (_fabs(angle) * config.ticks_per_degree_curved))))):
        if (angle < 0):
            set_motor(A, 0)
            set_motor(B, speed)
        if (angle > 0):
            set_motor(A, speed)
            set_motor(B, 0)

    off_motor(MotorAll)

def move_single_motor_distance(port, distance, power):  # _MF_2
    """
    驱动单个电机移动指定距离。
    """
    motor_speed = _fabs(power)
    reset_motor_encoder(A)
    reset_motor_encoder(B)
    reset_motor_encoder(C)
    reset_motor_encoder(D)

    if (port == 1):
        while (not (_fabs(int(motor_encoder(A))) > _fabs((distance * config.ticks_per_cm_motor)))):
            set_motor(A, (motor_speed * (distance / _fabs(distance))))
    elif (port == 2):
        while (not (_fabs(int(motor_encoder(B))) > _fabs((distance * config.ticks_per_cm_motor)))):
            set_motor(B, (motor_speed * (distance / _fabs(distance))))
    elif (port == 3):
        while (not (_fabs(int(motor_encoder(C))) > _fabs((distance * config.ticks_per_cm_motor)))):
            set_motor(C, (motor_speed * (distance / _fabs(distance))))
    else:
        while (not (_fabs(int(motor_encoder(D))) > _fabs((distance * config.ticks_per_cm_motor)))):
            set_motor(D, (motor_speed * (distance / _fabs(distance))))

    off_motor(MotorAll)

def turn_with_speed_profile(mini_power, max_power, dis, number1):  # _42315fe8a792e5baa6e8bdace5bcaf5fe69c80e5b08fe9809fe5baa6
    """
    使用梯形速度曲线进行转弯，实现平滑的加减速。
    """
    reset_motor_encoder(A)
    reset_motor_encoder(B)

    sub_distance = (dis / 2)
    gradient = (((max_power - mini_power) / dis) / 2)
    gradient2 = (((max_power - mini_power) / dis) / 2)
    offset = ((2 * max_power) - mini_power)
    passed_distance = 0

    while not ((passed_distance > sub_distance)):
        power = (mini_power + (passed_distance * gradient))
        set_motor(A, (power * number1))
        set_motor(B, (power * number1))
        wait(0.01)
        passed_distance = ((_fabs(int(motor_encoder(A))) + _fabs(int(motor_encoder(B)))) / 2)

    while not ((passed_distance > (_fabs(dis) * config.ticks_per_degree_in_place))):
        power = (offset - (passed_distance * gradient2))
        set_motor(A, (power * number1))
        set_motor(B, (power * number1))
        wait(0.01)
        passed_distance = ((_fabs(int(motor_encoder(A))) + _fabs(int(motor_encoder(B)))) / 2)

    off_motor(MotorAll)

def move_from_base(distance): #_4d465f305fe586b2e587bae59fbae59cb02ce8b79de7a6bb
    """
    机器人冲出基地的动作封装。
    """
    move_straight_synced(distance, 25)
