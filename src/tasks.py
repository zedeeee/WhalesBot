# -*- coding: utf-8 -*-
# =============================================================================
# Tasks & Navigation Module
# =============================================================================

"""
本模块定义了机器人可以执行的高级任务序列和导航逻辑。
"""

from whalesbot import *
from src import motion_control as mc
from src import actions

# =============================================================================
# Navigation Sequences (导航序列)
# =============================================================================

def sequence_start_from_base(sequence_id):  # _QU
    """
    机器人从基地出发的序列动作。

    Args:
        sequence_id (int): 出发序列的编号。
    """
    if (sequence_id == 1):
        mc.move_from_base(120)
        patrol_road(intersection_left, 40, 0.2)
        patrol_turn(turn_center, -25, 25)
        patrol_road(intersection_left, 40, 0.18)
        patrol_turn(turn_center, -25, 25)
        mc.patrol_line_for_distance(50, 30)
        start_motor_angle(20, 20, 330)
        patrol_turn(turn_center, -20, 20)
        patrol_time(25, 0.7)
    elif (sequence_id == 2):
        mc.move_from_base(120)
        patrol_road(intersection_left, 40, 0.2)
        patrol_turn(turn_center, -25, 25)
        mc.patrol_line_for_distance(750, 40)
        patrol_road(intersection_left, 35, 0.2)
        patrol_turn(turn_center, -25, 25)
        mc.patrol_line_for_distance(80, 25)
        patrol_time(20, 0.6)
    # ... (其他序列的完整实现将在这里添加)
    pass

def sequence_return_to_base(sequence_id):  # _HUI
    """
    机器人返回基地的序列动作。

    Args:
        sequence_id (int): 返回序列的编号。
    """
    if (sequence_id == 1):
        mc.pid_move_distance(100, -30, 15)
        mc.pid_turn_in_place(100, 50, 10)
        mc.pid_move_distance(600, -80, 15)
    elif (sequence_id == 2):
        mc.pid_move_distance(50, -30, 15)
        mc.turn_in_place(-40, 25)
        patrol_turn(turn_center, -25, 25)
        patrol_road(intersection_right, 40, 0)
        start_motor_time(10, 40, 0.2)
        mc.pid_move_distance(450, 80, 15)
    # ... (其他序列的完整实现将在这里添加)
    pass

def navigation_at_location_1(waypoint): # _L1
    # 稍后将在这里填充完整的函数实现
    pass
def navigation_at_location_2(waypoint): # _L2
    # 稍后将在这里填充完整的函数实现
    pass
def navigation_at_location_3(waypoint): # _L3
    # 稍后将在这里填充完整的函数实现
    pass
def navigation_at_location_4(waypoint): # _L4
    # 稍后将在这里填充完整的函数实现
    pass
def navigation_at_location_5(waypoint): # _L5
    # 稍后将在这里填充完整的函数实现
    pass
# ... (其他所有 _L* 函数的定义)

# =============================================================================
# High-Level Tasks (高级任务)
# =============================================================================

def run_task_1():  # _RW1
    """执行任务1：一个包含多个步骤的复杂任务"""
    sequence_start_from_base(1)
    actions.perform_action(2)
    navigation_at_location_1(2)
    actions.perform_action(1)
    navigation_at_location_2(3)
    actions.perform_action(8)
    navigation_at_location_3(4)
    actions.perform_action(9)
    navigation_at_location_4(91)
    actions.perform_action(4)
    # ... 原始任务序列的其余部分
    sequence_return_to_base(81)

def run_task_2():  # _RW2
    """执行任务2"""
    sequence_start_from_base(2)
    actions.perform_action(1)
    sequence_return_to_base(2)

def run_task_3():  # _RW3
    """执行任务3"""
    sequence_start_from_base(3)
    actions.perform_action(8)
    sequence_return_to_base(3)

def run_task_4():  # _RW4
    """执行任务4"""
    sequence_start_from_base(6)
    wait(0.75)
    set_motor_time(C, 20, 1.2)
    mc.pid_move_distance(35, -10, 8)
    sequence_return_to_base(6)

def run_task_5():  # _RW5
    """执行任务5"""
    sequence_start_from_base(5)
    actions.perform_action(6)
    sequence_return_to_base(5)

def run_task_6():  # _RW6
    """执行任务6"""
    sequence_start_from_base(1)
    actions.perform_action(2)
    sequence_return_to_base(1)

def run_task_7():  # _RW7
    """执行任务7"""
    sequence_start_from_base(4)
    actions.perform_action(9)
    sequence_return_to_base(4)

def run_task_8():  # _RW8
    """执行任务8"""
    sequence_start_from_base(91)
    actions.perform_action(4)
    sequence_return_to_base(91)

def run_task_9():  # _RW9
    """执行任务9"""
    sequence_start_from_base(81)
    actions.perform_action(3)
    sequence_return_to_base(81)
