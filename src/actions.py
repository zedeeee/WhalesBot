# -*- coding: utf-8 -*-
# =============================================================================
# Actions Module
# =============================================================================

"""
本模块包含由底层动作组合而成的中层复合动作。
"""

from whalesbot import *
from src import motion_control as mc

def perform_action(action_id):  # _RW
    """
    根据动作ID执行一个复合动作。

    Args:
        action_id (int): 动作的编号 (1-11)。
    """
    if (action_id == 1):
        action_reset_and_prepare()
    elif (action_id == 2):
        action_pickup_and_place()
    elif (action_id == 3):
        action_shake_item()
    elif (action_id == 4):
        action_deliver_item()
    elif (action_id == 5):
        action_complex_pickup()
    elif (action_id == 6):
        action_grab_and_move()
    elif (action_id == 7):
        action_push_and_pull()
    elif (action_id == 8):
        action_precise_grab()
    elif (action_id == 9):
        action_turn_and_deliver()
    elif (action_id == 10):
        action_grab_and_lift()
    elif (action_id == 11):
        action_long_distance_pickup()
    else:
        # 如果传入未知的ID，可以考虑添加日志或错误处理
        pass

def action_reset_and_prepare():  # _RW(1)
    """动作1：复位并准备"""
    wait(0.3)
    mc.pid_move_distance(32, -20, 10)
    wait(0.3)
    mc.pid_turn_in_place(3.5, -20, 10)
    wait(0)
    set_motor_time(C, -20, 0.7)
    set_motor_time(C, 10, 0.1)
    wait(0.3)
    start_motor_time(29, -22, 0.35)
    wait(0.3)
    start_motor_time(-10, 30, 0.15)
    wait(0.3)
    mc.pid_move_distance(30, -20, 10)
    set_motor_time(C, 30, 0.5)

def action_pickup_and_place():  # _RW(2)
    """动作2：拾取并放置"""
    start_motor_time(40, 40, 0.2)
    wait(0.3)
    start_motor_time(-30, -30, 0.4)
    wait(0.3)
    patrol_time(40, 0.5)
    wait(0.3)
    mc.pid_move_distance(140, -25, 10)
    set_motor_time(C, -30, 0.4)
    mc.pid_move_distance(70, 15, 8)
    set_motor_angle(C, 15, 90)
    wait(0.3)
    mc.pid_turn_in_place(12, -10, 8)
    wait(0.3)
    set_motor_time(C, 30, 0.25)
    mc.pid_turn_in_place(12, 10, 8)
    wait(0.3)
    patrol_time(25, 0.5)
    mc.pid_move_distance(60, -20, 10)

def action_shake_item():  # _RW(3)
    """动作3：摇晃物品"""
    wait(0.3)
    start_motor_angle(-25, -25, 130)
    set_motor_time(C, -30, 0.5)
    wait(0.5)
    mc.pid_turn_in_place(6, 13, 8)
    wait(0.5)
    set_motor_time(C, -30, 0.1)
    start_motor_time(18, 18, 0.25)
    wait(0.2)
    for _ in range(8):
        set_motor_time(C, -30, 0.1)
        start_motor_time(25, -17, 0.25)
        wait(0.1)
        start_motor_time(-15, 22, 0.25)
        wait(0.1)
    start_motor_time(10, -10, 0.1)
    start_motor_angle(-25, -25, 60)
    set_motor_time(C, 50, 0.35)
    mc.pid_turn_in_place(6, -4, 13)

def action_deliver_item():  # _RW(4)
    """动作4：交付物品"""
    wait(0.3)
    mc.pid_move_distance(60, -25, 8)
    set_motor_time(C, -30, 0.5)
    wait(0.3)
    set_motor_angle(C, 15, 30)
    wait(0.3)
    start_motor_time(13, 13, 0.4)
    start_motor_time(-10, -10, 0.1)
    set_motor_time(C, 50, 0.35)
    wait(0.3)
    set_motor_time(C, -15, 0.15)
    start_motor_angle(-25, -25, 110)
    wait(0.3)
    set_motor_time(C, 30, 0.3)

def action_complex_pickup():  # _RW(5)
    """动作5：复杂拾取"""
    wait(0.3)
    mc.pid_move_distance(57, -12, 12)
    wait(0.5)
    set_motor_time(C, -30, 0.5)
    mc.pid_turn_in_place(1.5, -12, 8)
    wait(0.3)
    set_motor_angle(C, 20, 25)
    mc.pid_turn_in_place(10, 15, 8)
    wait(0.3)
    set_motor_angle(C, 40, 35)
    wait(0.3)
    mc.pid_turn_in_place(4, -18, 8)
    set_motor_time(C, 50, 0.25)

def action_grab_and_move():  # _RW(6)
    """动作6：抓取并移动"""
    wait(0.2)
    mc.pid_move_distance(70, -25, 10)
    set_motor_time(C, -30, 0.5)
    wait(0.1)
    set_motor_angle(C, 30, 70)
    wait(0.2)
    mc.move_single_motor_distance(1, -21, 15)  # _MF_2
    wait(0.2)
    mc.pid_move_distance(60, 15, 10)
    wait(0.2)
    set_motor_time(C, -20, 0.25)
    wait(0.2)
    mc.pid_turn_in_place(4, 15, 8)
    set_motor_time(C, -20, 0.15)
    reset_timer()
    while not ((timer() > 0.25)):
        move(move_backward, 30)
        set_motor(C, -15)
    off_motor(MotorAll)
    reset_timer()
    wait(0.5)
    mc.pid_turn_in_place(0, 15, 15)
    set_motor_time(C, 15, 0.3)
    set_motor_time(C, 35, 0.3)
    mc.move_single_motor_distance(2, 8, 15)  # _MF_2
    start_motor_angle(-20, -20, 40)

def action_push_and_pull():  # _RW(7)
    """动作7：推拉操作"""
    wait(0.3)
    mc.pid_move_distance(90, -20, 10)
    mc.pid_turn_in_place(14, -20, 10)
    set_motor_time(C, -50, 0.5)
    mc.pid_turn_in_place(12, 20, 10)
    wait(0.3)
    set_motor_time(C, 50, 0.5)
    mc.patrol_line_for_distance(20, 15)

def action_precise_grab():  # _RW(8)
    """动作8：精确抓取"""
    wait(0.3)
    mc.pid_move_distance(90, -20, 10)
    mc.pid_turn_in_place(0, 15, 10)
    set_motor_time(C, -30, 0.5)
    mc.pid_turn_in_place(13, -20, 8)
    set_motor_time(C, 100, 0.3)
    mc.pid_turn_in_place(10, 20, 10)
    mc.patrol_line_for_distance(20, 15)

def action_turn_and_deliver():  # _RW(9)
    """动作9：转弯并交付"""
    wait(0.3)
    mc.pid_move_distance(50, -20, 10)
    wait(0.3)
    mc.pid_turn_in_place(170, 30, 8)
    wait(0.3)
    mc.pid_move_distance(190, -30, 8)
    set_motor_time(D, -30, 0.6)
    mc.pid_move_distance(170, 40, 10)
    mc.pid_turn_in_place(180, 40, 10)
    wait(0.3)

def action_grab_and_lift():  # _RW(10)
    """动作10：抓取并抬升"""
    wait(0.3)
    mc.pid_move_distance(80, -20, 10)
    wait(0.3)
    mc.pid_turn_in_place(11, 20, 8)
    set_motor_time(C, -30, 0.5)
    mc.pid_move_distance(50, 20, 8)
    wait(0.3)
    start_motor_time(-25, 30, 0.35)
    wait(0.2)
    mc.pid_turn_in_place(5, 15, 8)
    set_motor_time(C, 30, 0.5)

def action_long_distance_pickup():  # _RW(11)
    """动作11：长距离拾取"""
    wait(0.3)
    mc.pid_move_distance(140, -30, 10)
    set_motor_time(C, -30, 0.5)
    wait(0.2)
    set_motor_angle(C, 30, 80)
    wait(0.2)
    mc.pid_move_distance(70, 15, 8)
    set_motor_angle(C, 30, 30)
    start_motor_time(25, 25, 0.5)
    wait(0.5)
    set_motor_time(C, 30, 0.3)
    wait(0.3)
    mc.pid_move_distance(30, -20, 8)

def toggle_magnets():  # _QB
    """
    切换电磁铁，用于抓取或释放物体。
    """
    set_motor_time(D, -40, 0.45)
    set_magnet(P12, switch_off)
    set_magnet(P10, switch_on)
    wait(0.5)
    set_motor_time(D, 60, 0.3)
    wait(0.2)
    set_magnet(P10, switch_off)
    set_magnet(P12, switch_on)
    wait(0.2)

def action_warm_up_motors():  # _WM
    """
    预热电机并执行一系列校准动作。
    """
    set_motor_time(C, 30, 0.15)
    mc.move_straight_synced(20, 10)
    mc.move_straight_synced(20, 15)
    mc.move_straight_synced(70, 20)
    patrol_road(intersection_left, 20, 0)
    mc.patrol_line_for_distance(100, 25)
    patrol_time(20, 0.6)
    wait(0.3)
    mc.pid_move_distance(60, -17, 10)
    set_motor_time(C, -25, 0.25)
    wait(0.5)
    mc.pid_move_distance(350, -70, 10)
    set_motor_time(C, 30, 0.25)

def empty_task_placeholder(task_id): # _525fe69c89e6b094e6b3b5e79a84e4bbbbe58aa1e7a88be5ba8f
    """
    一个空的占位符任务函数。
    """
    pass
