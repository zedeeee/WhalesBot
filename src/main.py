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

# 全局状态变量，用于存储当前选择的任务ID
selected_task_id = 1  # var_e4bbbbe58aa1e7bc96e58fb7

def handle_task_selection():  # _RWXZ
    """
    处理左右按键输入，用于选择任务。
    """
    global selected_task_id
    if ((selected_task_id > 1) and button_pressed(key_left)):
        selected_task_id -= 1
        wait(0.2) # 增加延迟防止按键过快
    if ((selected_task_id < 10) and button_pressed(key_right)):
        selected_task_id += 1
        wait(0.2) # 增加延迟防止按键过快

def update_display():  # _PMXS
    """
    在屏幕上更新并显示当前选择的任务名称。
    """
    task_map = {
        1: "         RW1",
        2: "         RW2",
        3: "         RW3",
        4: "         RW4",
        5: "         RW5",
        6: "         RW6",
        7: "         RW7",
        8: "         RW8",
        9: "         RW9",
        10: "        HBJC" # 环境检测
    }
    display_text = task_map.get(selected_task_id, "     Unknown")
    show(4, display_text)
    wait(0.1)

def execute_selected_task():  # _ZXRW
    """
    当回车键被按下时，执行当前选定的任务。
    """
    task_map = {
        1: tasks.run_task_1,
        2: tasks.run_task_2,
        3: tasks.run_task_3,
        4: tasks.run_task_4,
        5: tasks.run_task_5,
        6: tasks.run_task_6,
        7: tasks.run_task_7,
        8: tasks.run_task_8,
        9: tasks.run_task_9,
    }

    if (button_pressed(key_enter)):
        task_func = task_map.get(selected_task_id)
        if task_func:
            show(4, f"   Running RW{selected_task_id}...")
            task_func()
        elif (selected_task_id == 10):
            show(4, "   Running HBJC...")
            patrol_ambient_detection() # 环境检测
            wait(2)

        # 任务执行后等待按键释放，防止重复执行
        while(button_pressed(key_enter)):
            wait(0.05)

        # 任务结束后重新显示选择界面
        show(1, "      Select Task")


def main():
    """
    主函数
    """
    # 初始化机器人硬件和传感器
    patrol_single_initialization(A, 100, B, -100, P1, P2, P3, P4, P5)
    show(1, "      Select Task")
    wait(0.1)

    # 主循环
    while True:
        handle_task_selection()
        update_display()
        execute_selected_task()

if __name__ == '__main__':
    main()
