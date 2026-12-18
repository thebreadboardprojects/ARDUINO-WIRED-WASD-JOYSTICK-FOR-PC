
import serial
import pyautogui
import time

# Arduino connection
arduino = serial.Serial('COM8', 9600, timeout=1)
time.sleep(2)
arduino.reset_input_buffer()

# Joystick thresholds
CENTER_LOW = 350
CENTER_HIGH = 650

# Track currently pressed keys
pressed_keys = set()

print("Joystick Keyboard Controller Started")
print("Move joystick to control WASD. Press Ctrl+C to stop.")

try:
    while True:
        data = arduino.readline().decode(errors='ignore').strip()

        if not data:
            continue

        try:
            x, y, button = map(int, data.split(','))
        except ValueError:
            continue

        new_keys = set()

        if y < CENTER_LOW:
            new_keys.add('w')
        elif y > CENTER_HIGH:
            new_keys.add('s')

        if x < CENTER_LOW:
            new_keys.add('a')
        elif x > CENTER_HIGH:
            new_keys.add('d')

        if button == 0:
            new_keys.add('space')

        # Release keys no longer active
        for key in pressed_keys - new_keys:
            pyautogui.keyUp(key)

        # Press newly activated keys
        for key in new_keys - pressed_keys:
            pyautogui.keyDown(key)

        pressed_keys = new_keys

except KeyboardInterrupt:
    print("\nController stopped")

finally:
    for key in pressed_keys:
        pyautogui.keyUp(key)

    arduino.close()
    print("All keys released.")
