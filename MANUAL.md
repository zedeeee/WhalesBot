# WhalesBot 开发手册

本文档为 `WhalesBot` 机器人平台的开发提供详尽的指导、API参考和代码示例。

## 1. 核心概念：Python-to-C 编译环境

与标准Python环境不同，`WhalesBot` 的开发环境基于一个特殊的 **Python-to-C 转译器** (`pytoc.py`)。我们编写的 `.py` 脚本在部署前会被转换成C语言代码，然后编译并在机器人的 `STM32` 微控制器上运行。

这一核心机制导致了一系列严格的开发约束。**开发者必须时刻牢记，我们编写的不是真正的Python，而是一个遵循Python语法的、可被编译为C代码的脚本。**

## 2. 开发环境约束

所有代码都必须严格遵守以下限制：

### 2.1 文件格式与编码
- **入口文件**: 机器人只执行一个扩展名为 `.wmpy` 的文件。该文件由构建脚本 (`build.py` 或 `build_test.py`) 生成。
- **文件编码**: 所有源文件和最终生成的 `.wmpy` 文件都 **必须** 使用 `GB2312` 编码。

### 2.2 模块和库
- **唯一导入**: 代码中只允许出现 `from whalesbot import *` 这一句导入。它在编译时会被转换为 C 代码的 `#include "whalesbot.h"`。
- **无标准库**: 无法导入和使用任何 Python 标准库 (如 `math`, `os` 等)。所有数学运算等功能必须依赖 `whalesbot.py` 提供的 `math_*` 系列函数，或自行实现。

### 2.3 语言特性限制
由于代码最终会被转译为C，以下Python特性 **不被支持**：
- `global` 关键字。
- 字典 `{}` 和列表 `[]` 的字面量声明。
- 间接函数调用 (将函数赋值给变量后再调用)。
- `if __name__ == '__main__':` 入口点。
- 内置的 `str()` 函数。
- 文档字符串 (`"""..."""`) 会在编译时被忽略。

### 2.4 API 和硬件行为
- **`show()` 函数**: `show(line, text)` 的实际行为是 **1.清空整个屏幕 -> 2.在指定行号显示内容**。为避免屏幕闪烁，应在单次调用中使用 `\n` 来显示多行文本。
- **`clear_screen()` 函数**: 这是一个有效的API，可以直接调用以清空屏幕。
- **全局变量初始化**: 全局变量必须使用编译时常量进行初始化。

## 3. API 常量参考

在调用API函数时，需要使用大量的预定义ID。

### 3.1 电机 ID (`Motor_ID`)
| 常量名 | ID | 描述 |
| --- | --- | --- |
| `MotorAll` | 0 | 所有电机 |
| `A` | 1 | 电机A |
| `B` | 2 | 电机B |
| `C` | 3 | 电机C |
| `D` | 4 | 电机D |
| `F` | 5 | 电机F |

### 3.2 端口 ID (`Port_ID`)
| 常量范围 | 描述 |
| --- | --- |
| `P1` - `P12` | 传感器/执行器端口 1-12 |
| `S1` - `S18` | 舵机端口 1-18 |

### 3.3 按键 ID (`Key_ID`)
| 常量名 | ID | 描述 |
| --- | --- | --- |
| `key_enter` | 1 | Enter键 |
| `key_left` | 2 | 左键 |
| `key_right` | 3 | 右键 |

### 3.4 颜色 ID (`Color_ID`)
| 常量名 | ID | 描述 |
| --- | --- | --- |
| `color_white` | 1 | 白色 |
| `color_yellow`| 2 | 黄色 |
| `color_purple`| 3 | 紫色 |
| `color_cyan` | 4 | 青色 |
| `color_red` | 5 | 红色 |
| `color_green` | 6 | 绿色 |
| `color_blue` | 7 | 蓝色 |
| `color_black` | 8 | 黑色 |

---
*（手册正在编写中，后续将补充完整的函数API参考和代码示例...）*

## 4. API 函数参考

本章节详细列出了 `whalesbot.py` 中可用的所有函数。

### 4.1 运动控制 (Motor Control)

#### 4.1.1 基础电机控制
- `set_motor(motor_id, speed)`
  - **功能**: 设置单个电机的速度。
  - **参数**:
    - `motor_id` (int): 电机ID (例如 `A`, `B`, `MotorAll`)。
    - `speed` (int): 速度值，通常为 -100 到 100。
  - **返回**: `void`

- `set_dual_motor(motor1_id, motor1_speed, motor2_id, motor2_speed)`
  - **功能**: 同时设置两个电机的速度。
  - **参数**: 电机1的ID和速度，电机2的ID和速度。
  - **返回**: `void`

- `stop_move()`
  - **功能**: 停止所有电机的运动，是 `set_motor(MotorAll, 0)` 的便捷写法。
  - **返回**: `void`

- `off_motor(motor_id)`
  - **功能**: 断开指定电机的电源。
  - **参数**: `motor_id` (int)。
  - **返回**: `void`

- `reverse_motor(motor_id)`
  - **功能**: 翻转指定电机的默认方向。
  - **参数**: `motor_id` (int)。
  - **返回**: `void`

#### 4.1.2 带参运动控制
- `set_motor_time(motor_id, speed, time)`
  - **功能**: 让单个电机以指定速度运行一段固定时间。
  - **参数**:
    - `motor_id` (int)
    - `speed` (int)
    - `time` (float): 运行时间（秒）。
  - **返回**: `void`

- `set_motor_angle(motor_id, speed, angle)`
  - **功能**: 让单个电机转动指定的角度。
  - **参数**:
    - `motor_id` (int)
    - `speed` (int)
    - `angle` (int): 转动角度。
  - **返回**: `void`

- `move(move_type, speed)`
  - **功能**: 控制机器人整体移动。
  - **参数**:
    - `move_type` (int): 移动类型 (`move_forward`, `move_backward`, `move_turnleft`, `move_turnright`)。
    - `speed` (int): 速度。
  - **返回**: `void`

#### 4.1.3 编码器
- `motor_encoder(motor_id)`
  - **功能**: 读取指定电机的编码器值。
  - **参数**: `motor_id` (int)。
  - **返回**: `int` - 当前编码器读数。

- `reset_motor_encoder(motor_id)`
  - **功能**: 将指定电机的编码器值清零。
  - **参数**: `motor_id` (int)。
  - **返回**: `void`

### 4.2 屏幕与LED (Display & LED)

- `show(line, string, ...)`
  - **功能**: 在屏幕指定行显示格式化字符串。**此函数会先清空整个屏幕**。
  - **参数**:
    - `line` (int): 显示的起始行号。
    - `string` (string): 要显示的格式化字符串 (类似C的`printf`)。
    - `...`: 可变参数，用于填充字符串中的格式符。
  - **返回**: `void`

- `clear_screen()`
  - **功能**: 清空屏幕上的所有内容。
  - **返回**: `void`

- `display_symbol(port_id, symbol_id)`
  - **功能**: 在指定的LED点阵屏上显示预设符号。
  - **参数**:
    - `port_id` (int): LED屏连接的端口 (`P1`-`P12`)。
    - `symbol_id` (int): `LED_symbol_*` 系列常量。
  - **返回**: `void`

- `off_LED(port_id)`
  - **功能**: 关闭指定端口的LED点阵屏。
  - **参数**: `port_id` (int)。
  - **返回**: `void`

---
*（手册正在编写中，后续将补充传感器、声音、逻辑控制等API...）*

### 4.3 传感器 (Sensors)

#### 4.3.1 巡线与灰度传感器
- `get_integrated_grayscale(port_id, channel_id)`
  - **功能**: 读取集成灰度传感器的指定通道的值。
  - **参数**: `port_id` (int), `channel_id` (int)。
  - **返回**: `int` - 灰度值。

- `integrated_grayscale_detected(port_id, channel_id, line_type)`
  - **功能**: 判断集成灰度传感器的指定通道是否检测到特定类型的线。
  - **参数**: `port_id` (int), `channel_id` (int), `line_type` (int) (`black_line` 或 `white_line`)。
  - **返回**: `int` - 1 表示检测到，0 表示未检测到。

- `get_single_grayscale(port_id)`
  - **功能**: 读取单个灰度传感器的值。
  - **参数**: `port_id` (int)。
  - **返回**: `int` - 灰度值。

#### 4.3.2 距离与障碍物传感器
- `get_infrared_distance(port_id)`
  - **功能**: 读取红外传感器的距离值。
  - **参数**: `port_id` (int)。
  - **返回**: `int` - 距离值。

- `obstacle_infrared_detected(port_id)`
  - **功能**: 判断红外传感器是否检测到障碍物。
  - **参数**: `port_id` (int)。
  - **返回**: `int` - 1 表示检测到，0 表示未检测到。

- `get_ultrasonic_distance(port_id)`
  - **功能**: 读取超声波传感器的距离值。
  - **参数**: `port_id` (int)。
  - **返回**: `int` - 距离值（通常是厘米）。

#### 4.3.3 其他传感器
- `touch_switch_pressed(port_id)`
  - **功能**: 判断触摸开关是否被按下。
  - **参数**: `port_id` (int)。
  - **返回**: `int` - 1 表示被按下，0 表示未按下。

- `button_pressed(key_id)`
  - **功能**: 判断主控板上的按键是否被按下。
  - **参数**: `key_id` (int) (`key_enter`, `key_left`, `key_right`)。
  - **返回**: `int` - 1 表示被按下，0 表示未按下。

- `color_detected(port_id, color_id)`
  - **功能**: 判断颜色传感器是否检测到指定颜色。
  - **参数**: `port_id` (int), `color_id` (int) (`color_*` 系列常量)。
  - **返回**: `int` - 1 表示检测到，0 表示未检测到。

### 4.4 声音与计时器 (Sound & Timer)

- `play_sound(sound_id)`
  - **功能**: 播放预设的声音。
  - **参数**: `sound_id` (int) (`sound_*` 系列常量)。
  - **返回**: `void`

- `buzzer_note(pitch, duration)`
  - **功能**: 控制蜂鸣器发出指定音调和时长的声音。
  - **参数**: `pitch` (int) (音高), `duration` (int) (持续时间)。
  - **返回**: `void`

- `timer()`
  - **功能**: 获取自上次重置以来经过的时间。
  - **返回**: `float` - 经过的秒数。

- `reset_timer()`
  - **功能**: 重置内部计时器。
  - **返回**: `void`

- `wait(sec)`
  - **功能**: 程序暂停指定的秒数。
  - **参数**: `sec` (float)。
  - **返回**: `void`


## 5. 代码示例

本章节提供一些从 `tests/test_motion.py` 中提取的代码片段，以展示API的实际用法。

### 5.1 示例：实时显示所有电机编码器

此示例展示了如何在一个循环中持续读取四个电机的编码器值，并使用 `show()` 函数和 `\n` 换行符将它们显示在屏幕上，直到用户按下Enter键退出。

```python
def run_encoder_display_test():
    """
    实时显示所有四个电机编码器的值，直到用户按下Enter键退出。
    """
    show(1, " Encoder Watcher")
    show(3, " Press ENTER to exit.")

    # 等待按键释放，防止进入测试的按键立即触发退出
    while(button_pressed(key_enter)):
        wait(0.05)

    # 循环显示，直到Enter键被按下
    while not button_pressed(key_enter):
        # 使用 \n 在一个 show 调用中显示多行
        show(5, "A:%d B:%d\\nC:%d D:%d",
             int(motor_encoder(A)),
             int(motor_encoder(B)),
             int(motor_encoder(C)),
             int(motor_encoder(D)))
        wait(0.05)

    # 清理屏幕
    clear_screen()
```

### 5.2 示例：梯形加减速运动控制

这个更复杂的示例演示了如何实现一个精确的梯形加减速运动，让机器人前进指定的距离。

它综合运用了电机初始化、编码器读取、速度计算和屏幕实时更新等多种API。

```python
def run_acceleration_test():
    """
    在硬件上运行梯形加减速曲线测试，验证电机驱动。
    """
    # --- 1. 定义测试参数 ---
    TICKS_PER_CM = 46.7
    target_distance_cm = 150.0
    max_speed = 100.0
    min_speed = 20.0

    target_encoder_ticks = (target_distance_cm * TICKS_PER_CM)

    # --- 2. 计算加速和减速的距离阈值 ---
    acceleration_distance = target_encoder_ticks * 0.3
    deceleration_start = target_encoder_ticks * 0.85

    show(2, "Target: %d cm\\nTicks: %d", int(target_distance_cm), int(target_encoder_ticks))
    wait(3)

    # --- 3. 初始化电机 ---
    reset_motor_encoder(A)
    reset_motor_encoder(B)
    reverse_motor(B)  # 确保两个电机方向相同
    wait(0.1)

    # --- 4. 核心驱动循环 ---
    while (target_encoder_ticks > _fabs(int(motor_encoder(A)))):
        current_pos = _fabs(int(motor_encoder(A)))
        motor_speed = 0.0

        # 根据当前位置判断处于哪个阶段（加速、匀速、减速）
        if current_pos < acceleration_distance:
            # 加速阶段：速度线性增加
            motor_speed = min_speed + ((max_speed - min_speed) * (current_pos / acceleration_distance))
        elif current_pos < deceleration_start:
            # 匀速阶段：保持最大速度
            motor_speed = max_speed
        else:
            # 减速阶段：速度线性减小
            decel_path = target_encoder_ticks - deceleration_start
            if decel_path > 0:
                motor_speed = max_speed - ((max_speed - min_speed) * ((current_pos - deceleration_start) / decel_path))

        # 保证最低速度
        if motor_speed < min_speed:
            motor_speed = min_speed

        # 更新仪表盘显示
        _update_dashboard(current_pos, motor_speed, motor_encoder(A), motor_encoder(B), motor_encoder(C), motor_encoder(D), False)

        # 驱动电机
        set_motor(A, motor_speed)
        set_motor(B, motor_speed)

        wait(0.01)

    # --- 5. 测试结束，清理 ---
    stop_move()
    reverse_motor(B) # 恢复电机方向

    # 显示最终状态
    final_pos = _fabs(int(motor_encoder(A)))
    _update_dashboard(final_pos, 0, motor_encoder(A), motor_encoder(B), motor_encoder(C), motor_encoder(D), True)
    wait(3)
```