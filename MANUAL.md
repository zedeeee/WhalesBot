# WhalesBot 开发者手册 (最终版)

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
- **`show()` / `display_line()` 函数**: 这两个函数功能相同，实际行为是 **1.清空整个屏幕 -> 2.在指定行号显示内容**。为避免屏幕闪烁，应在单次调用中使用 `\n` 来显示多行文本。
- **`clear_screen()` 函数**: 这是一个有效的API，可以直接调用以清空屏幕。
- **全局变量初始化**: 全局变量必须使用编译时常量进行初始化。

## 3. API 常量参考

<details>
<summary>点击展开所有常量定义</summary>

### 电机 ID (`Motor_ID`)
| 常量名 | ID |
| --- | --- |
| `MotorAll` | 0 |
| `A`, `B`, `C`, `D`, `F` | 1, 2, 3, 4, 5 |

### 端口 ID (`Port_ID`)
- **通用端口**: `P1` - `P12`
- **舵机端口**: `S1` - `S18`

### 按键 ID (`Key_ID`)
| 常量名 | ID |
| --- | --- |
| `key_enter`| 1 |
| `key_left` | 2 |
| `key_right`| 3 |

### 声音 ID (`Sound_ID`)
- **提示音**: `sound_hi`, `sound_welcome`, `sound_thanks`, `sound_concerned`, `sound_bye`
- **动物声**: `sound_duck`, `sound_bird`, `sound_horse`, `sound_sheep`, `sound_cat`, `sound_dog`, `sound_cattle`, `sound_dinosaur`, `sound_cock`
- **交通声**: `sound_airplane`, `sound_helicopter`, `sound_horn`, `sound_automobile`, `sound_cannon`, `sound_tank`, `sound_brake`
- **人声/环境**: `sound_heartbeat`, `sound_laugh`, `sound_wow`, `sound_whistling`
- **钢琴音**: `sound_piano_do`, `sound_piano_re`, `sound_piano_mi`, `sound_piano_fa`, `sound_piano_so`, `sound_piano_la`, `sound_piano_si`, `sound_piano_DO`
- **英文提示**: `sound_hi_en`, `sound_welcome_en`, `sound_concerned_en`, `sound_thanks_en`, `sound_bye_en`

### LED 符号与表情 ID
- **符号 (`LED_Symbol_ID`)**: `LED_symbol_question_mark`, `LED_symbol_exclamation`, `LED_symbol_dollar`, `LED_symbol_equal`, `LED_symbol_plus`, `LED_symbol_minus`, 数字 `0-9`, 字母 `A-Z`, `LED_symbol_big_heart`, `LED_symbol_little_heart`, `LED_symbol_forward`, `LED_symbol_backward`, `LED_symbol_turnleft`, `LED_symbol_turnright`, `LED_symbol_GO`, `LED_symbol_stop`
- **表情 (`LED_Emo_ID`)**: `LED_emoji_eye`, `LED_emoji_smile`, `LED_emoji_sad`, `LED_emoji_naughty`, `LED_emoji_surprised`, `LED_emoji_flare`, `LED_emoji_tears`, `LED_emoji_avarice`, `LED_emoji_beckoning`, `LED_emoji_anger`, `LED_emoji_dizzy`, `LED_emoji_grim`

### 巡线相关 ID
- **路口类型 (`Intersection_Type`)**: `intersection_left`, `intersection_T`, `intersection_right`
- **转向类型 (`Turn_Type`)**: `turn_left`, `turn_center`, `turn_right`
- **线颜色 (`Line_Type`)**: `black_line`, `white_line`

### 移动类型 (`Move_Type`)
- `move_forward`, `move_backward`, `move_turnleft`, `move_turnright`

### 颜色 ID (`Color_ID`)
- `color_white`, `color_yellow`, `color_purple`, `color_cyan`, `color_red`, `color_green`, `color_blue`, `color_black`

### AI 视觉与语音 ID
- **图像 (`AI_Image_ID`)**: `AI_images_0` to `AI_images_9`, `AI_images_up`, `AI_images_down`, `AI_image_turn_left`, `AI_image_turn_right`, `AI_image_turn_around_left`, `AI_image_turn_around_right`, 水果，十二生肖等。
- **语音 (`AI_Voices_ID`)**: `AI_voices_stop`, `AI_voices_advance`, `AI_voices_turnright`, `AI_voices_backward`, `AI_voices_startup`, `AI_voices_singsong`, `AI_voices_turnleft`, `AI_voices_start`, `AI_voice_lightoff`, `AI_voice_lighton`, `AI_voices_dance`, `AI_voice_turnaround`

</details>

## 4. API 函数参考

### 4.1 运动控制 (Motor Control)
- `set_motor(motor_id, speed)`: 设置单个电机速度。
- `set_dual_motor(motor1_id, motor1_speed, motor2_id, motor2_speed)`: 同时设置两个电机速度。
- `set_motor_time(motor_id, speed, time)`: 控制电机按指定速度运行固定时间。
- `set_motor_angle(motor_id, speed, angle)`: 控制电机转动指定角度。
- `set_motor_cycles(motor_id, speed, cycles)`: 控制电机转动指定圈数。
- `reverse_motor(motor_id)`: 翻转电机方向。
- `off_motor(motor_id)`: 关闭电机。
- `move(move_type, speed)`: 按指定方式和速度整体移动。
- `move_time(move_type, speed, time)`: 整体移动指定时间。
- `move_cycles(move_type, speed, cycles)`: 整体移动指定圈数。
- `stop_move()`: 停止所有移动。
- `motor_encoder(motor_id)`: 读取电机编码器值。
- `reset_motor_encoder(motor_id)`: 重置电机编码器。

### 4.2 舵机 (Servo)
- `set_servo_angle(servo_id, speed, angle)`: 设置舵机到指定角度。
- `set_servo_rotation(servo_id, speed)`: 设置舵机以指定速度连续转动。
- `set_smart_servo_angle(Id, power, angle)`: 设置智能舵机角度。
- `set_smart_servo(Id, power)`: 设置智能舵机连续转动。
- `Servo_IDscan()`: 扫描并返回一个舵机ID。

### 4.3 显示与LED
- `show(line, string, ...)`: 在指定行显示格式化字符串 (会清屏)。
- `display_line(line, string, ...)`: `show` 的别名。
- `clear_screen()`: 清空屏幕。
- `display_emotion(left_port_id, right_port_id, emotiom_id)`: 在双LED点阵屏上显示表情。
- `display_symbol(port_id, symbol_id)`: 在单LED点阵屏上显示符号。
- `display_custom(port_id, led_maritx)`: 自定义LED点阵屏显示内容。
- `off_LED(port_id)` / `off_emotion(...)`: 关闭LED点阵屏。
- `display_digital_tube(port_id, value)`: 在数码管上显示数字。
- `off_digital_tube(port_id)`: 关闭数码管。
- `set_RGB(port_id, colorR, colorG, colorB)`: 设置RGB灯颜色。
- `set_RGB_color(port_id, color_id)`: 使用颜色ID设置RGB灯。
- `off_RGB_color(port_id)`: 关闭RGB灯。

### 4.4 声音与蜂鸣器
- `play_sound(sound_id)`: 播放预设音效。
- `buzzer_note(pitch, duration)`: 蜂鸣器发声。

### 4.5 传感器 (Sensors)
- **灰度**: `get_integrated_grayscale(port_id, channel_id)`, `get_single_grayscale(port_id)`
- **距离**: `get_infrared_distance(port_id)`, `get_ultrasonic_distance(port_id)`, `get_tof(port_id)`
- **障碍物检测**: `obstacle_infrared_detected(port_id)`, `obstacle_ultrasonic_detected(port_id)`
- **环境**: `get_ambient_light(port_id)`, `get_temperature(port_id)`, `get_humidity(port_id)`, `get_sound_volume(port_id)`, `get_pressure(port_id, type)`
- **状态**: `touch_switch_pressed(port_id)`, `button_pressed(key_id)`, `magnetic_detected(port_id)`
- **颜色**: `color_value(port_id)`, `color_detected(port_id, color_id)`
- **其他**: `get_flame(port_id)`, `magnetic_encoder(port_id, channel)`

### 4.6 AI 视觉与语音
- `get_AI_image(port_id)`: 获取识别到的图像ID。
- `get_AI_voice()`: 获取识别到的语音ID。
- `get_gesture(port_id)`: 获取识别到的手势ID。

### 4.7 高级巡线
- **初始化**: `patrol_single_initialization(...)`, `patrol_integrated_initialization(...)`
- **执行**: `patrol_speed(speed)`, `patrol_time(speed, time)`, `patrol_road(type, speed, time)`, `patrol_turn(turn_type, left_speed, right_speed)`
- **底层控制**: `start_motor_time(left_speed, right_speed, time)`, `start_motor_angle(left_speed, right_speed, angle)`, `start_motor_sensor(...)`

### 4.8 专用模块
- **机械臂**: `robotic_arm_init(...)`, `robotic_arm_set_pos(...)`
- **麦克纳姆轮**: `patrol_init_mecanum_wheel_integrated(...)`, `mecanum_wheel_ctrl(power, angle)`, `mecanum_wheel_turn(direction, power)`

### 4.9 逻辑, I/O & 存储
- `get_digital_input(port_id)`, `set_digital_output(port_id, state)`
- `get_analog_input(port_id)`
- `read_EEPROM(address)`, `write_EEPROM(address, value)`

### 4.10 计时与延时
- `timer()`: 获取计时器时间 (秒)。
- `reset_timer()`: 重置计时器。
- `wait(sec)`: 等待指定秒数。

### 4.11 数学运算
- `random_number(min, max)`: 随机数。
- `math_abs(n)`, `math_round(n)`, `math_floor(n)`, `math_ceiling(n)`, `math_sqrt(n)`, `math_modulus(a, b)`
- 三角函数: `math_sin(n)`, `math_cos(n)`, `math_tan(n)`, `math_asin(n)`, `math_acos(n)`, `math_atan(n)`
- 对数与指数: `math_ln(n)`, `math_log(n)`, `math_exp(n)`, `math_pow10(n)`

## 5. 代码示例

### 5.1 示例：实时显示所有电机编码器
```python
def run_encoder_display_test():
    show(1, " Encoder Watcher")
    show(3, " Press ENTER to exit.")

    while(button_pressed(key_enter)):
        wait(0.05)

    while not button_pressed(key_enter):
        show(5, "A:%d B:%d\\nC:%d D:%d",
             int(motor_encoder(A)), int(motor_encoder(B)),
             int(motor_encoder(C)), int(motor_encoder(D)))
        wait(0.05)
    clear_screen()
```

### 5.2 示例：梯形加减速运动控制
```python
def run_acceleration_test():
    TICKS_PER_CM = 46.7
    target_distance_cm = 150.0
    max_speed = 100.0
    min_speed = 20.0
    target_encoder_ticks = (target_distance_cm * TICKS_PER_CM)

    acceleration_distance = target_encoder_ticks * 0.3
    deceleration_start = target_encoder_ticks * 0.85

    show(2, "Target: %d cm\\nTicks: %d", int(target_distance_cm), int(target_encoder_ticks))
    wait(3)

    reset_motor_encoder(A)
    reset_motor_encoder(B)
    reverse_motor(B)
    wait(0.1)

    while (target_encoder_ticks > math_abs(int(motor_encoder(A)))):
        current_pos = math_abs(int(motor_encoder(A)))
        motor_speed = 0.0

        if current_pos < acceleration_distance:
            motor_speed = min_speed + ((max_speed - min_speed) * (current_pos / acceleration_distance))
        elif current_pos < deceleration_start:
            motor_speed = max_speed
        else:
            decel_path = target_encoder_ticks - deceleration_start
            if decel_path > 0:
                motor_speed = max_speed - ((max_speed - min_speed) * ((current_pos - deceleration_start) / decel_path))

        if motor_speed < min_speed:
            motor_speed = min_speed

        show(3, "Pos:%d Spd:%d\\nA:%d B:%d", int(current_pos), int(motor_speed), int(motor_encoder(A)), int(motor_encoder(B)))

        set_motor(A, motor_speed)
        set_motor(B, motor_speed)
        wait(0.01)

    stop_move()
    reverse_motor(B)
    wait(3)
```
