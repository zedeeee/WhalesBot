# -*- coding: utf-8 -*-
# =============================================================================
# Test Runner - Main Entry Point
# =============================================================================

from whalesbot import *
# 导入所有测试模块
from tests import test_motion

# --- 测试配置 ---
# 随着测试用例的增加，更新此处的总数
TOTAL_TESTS = 3

def handle_test_selection(current_test_id):
    """
    处理左右按键输入，用于选择测试用例。
    """
    new_test_id = current_test_id
    if ((new_test_id > 1) and button_pressed(key_left)):
        new_test_id -= 1
        wait(0.2)
    if ((new_test_id < TOTAL_TESTS) and button_pressed(key_right)):
        new_test_id += 1
        wait(0.2)
    return new_test_id

def update_test_display(test_id):
    """
    在屏幕上更新并显示当前选择的测试名称。
    """
    if test_id == 1:
        show(4, " Test: Accel")  # 测试1: 加减速曲线
    elif test_id == 2:
        show(4, " Test: Encoders") # 测试2: 编码器监视
    elif test_id == 3:
        show(4, " Test: S-Curve") # 测试3: S型曲线
    else:
        show(4, "   Unknown Test")
    wait(0.1)

def execute_selected_test(test_id):
    """
    当回车键被按下时，执行当前选定的测试。
    """
    if (button_pressed(key_enter)):
        # 运行测试前“清屏”
        show(1, "")
        show(2, "")
        show(3, "")
        show(4, "")
        show(5, "")
        show(6, "")

        if test_id == 1:
            show(1, " Running Test:")
            show(2, "  Acceleration")
            test_motion.run_acceleration_test()  # 执行测试函数
        elif test_id == 2:
            test_motion.run_encoder_display_test() # 执行编码器监视函数
        elif test_id == 3:
            show(1, " Running Test:")
            show(2, "    S-Curve")
            test_motion.run_scurve_test() # 执行S型曲线测试

        # 等待按键释放，防止重复执行
        while(button_pressed(key_enter)):
            wait(0.05)

        # 测试结束后，恢复主选择界面
        show(1, "")
        show(2, "")
        show(3, "")
        show(4, "")
        show(5, "")
        show(6, "")
        show(1, "      Select Test")

# =============================================================================
# Script Execution Starts Here
# =============================================================================

# 初始化机器人硬件
patrol_single_initialization(A, 100, B, -100, P1, P2, P3, P4, P5)
show(1, "      Select Test")
wait(0.1)

# 初始化测试ID
selected_test_id = 1

# 主循环
while True:
    selected_test_id = handle_test_selection(selected_test_id)
    update_test_display(selected_test_id)
    execute_selected_test(selected_test_id)
