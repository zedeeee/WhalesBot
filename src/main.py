# -*- coding: utf-8 -*-
# =============================================================================
# Main Application Entry Point
# =============================================================================

"""
本文件是整个应用程序的主入口点。
它包含主循环、用户界面交互（任务选择）和任务调度逻辑。
"""

from whalesbot import *
from src import tasks

def handle_task_selection(current_task_id):  # _RWXZ
    """
    处理左右按键输入，用于选择任务。
    通过返回值更新任务ID，以避免使用任何形式的共享状态。
    """
    new_task_id = current_task_id
    if ((new_task_id > 1) and button_pressed(key_left)):
        new_task_id -= 1
        wait(0.2) # 增加延迟防止按键过快
    if ((new_task_id < 10) and button_pressed(key_right)):
        new_task_id += 1
        wait(0.2) # 增加延迟防止按键过快
    return new_task_id

def update_display(task_id):  # _PMXS
    """
    在屏幕上更新并显示当前选择的任务名称。
    """
    display_text = "     Unknown"
    if task_id == 1:
        display_text = "         RW1"
    elif task_id == 2:
        display_text = "         RW2"
    elif task_id == 3:
        display_text = "         RW3"
    elif task_id == 4:
        display_text = "         RW4"
    elif task_id == 5:
        display_text = "         RW5"
    elif task_id == 6:
        display_text = "         RW6"
    elif task_id == 7:
        display_text = "         RW7"
    elif task_id == 8:
        display_text = "         RW8"
    elif task_id == 9:
        display_text = "         RW9"
    elif task_id == 10:
        display_text = "        HBJC" # 环境检测

    show(4, display_text)
    wait(0.1)

def execute_selected_task(task_id):  # _ZXRW
    """
    当回车键被按下时，执行当前选定的任务。
    """
    if (button_pressed(key_enter)):
        if task_id == 1:
            show(4, "   Running RW1...")
            tasks.run_task_1()
        elif task_id == 2:
            show(4, "   Running RW2...")
            tasks.run_task_2()
        elif task_id == 3:
            show(4, "   Running RW3...")
            tasks.run_task_3()
        elif task_id == 4:
            show(4, "   Running RW4...")
            tasks.run_task_4()
        elif task_id == 5:
            show(4, "   Running RW5...")
            tasks.run_task_5()
        elif task_id == 6:
            show(4, "   Running RW6...")
            tasks.run_task_6()
        elif task_id == 7:
            show(4, "   Running RW7...")
            tasks.run_task_7()
        elif task_id == 8:
            show(4, "   Running RW8...")
            tasks.run_task_8()
        elif task_id == 9:
            show(4, "   Running RW9...")
            tasks.run_task_9()
        elif (task_id == 10):
            show(4, "   Running HBJC...")
            patrol_ambient_detection() # 环境检测
            wait(2)

        # 任务执行后等待按键释放，防止重复执行
        while(button_pressed(key_enter)):
            wait(0.05)

        # 任务结束后重新显示选择界面
        show(1, "      Select Task")

# =============================================================================
# Script Execution Starts Here
# =============================================================================

# 初始化机器人硬件和传感器
patrol_single_initialization(A, 100, B, -100, P1, P2, P3, P4, P5)
show(1, "      Select Task")
wait(0.1)

# 初始化任务ID
selected_task_id = 1  # var_e4bbbbe58aa1e7bc96e58fb7

# 主循环
while True:
    selected_task_id = handle_task_selection(selected_task_id)
    update_display(selected_task_id)
    execute_selected_task(selected_task_id)
