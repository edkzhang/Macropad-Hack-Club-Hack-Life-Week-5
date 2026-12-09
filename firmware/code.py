"""CircuitPython firmware for the XIAO RP2040 macropad."""

import board
import keypad
import rotaryio
import time
import usb_hid

from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

# GP0–GP3 = four keys; GP4/GP5 = rotary encoder; GP6 = encoder button.
# All inputs connect to GND when pressed.
KEY_BINDINGS = (
    (Keycode.CONTROL, Keycode.C),                  # Key 1: Copy
    (Keycode.CONTROL, Keycode.V),                  # Key 2: Paste
    (Keycode.CONTROL, Keycode.Z),                  # Key 3: Undo
    (Keycode.CONTROL, Keycode.SHIFT, Keycode.Z),   # Key 4: Redo
)

keys = keypad.Keys(
    (board.GP0, board.GP1, board.GP2, board.GP3, board.GP6),
    value_when_pressed=False,
    pull=True,
)

encoder = rotaryio.IncrementalEncoder(board.GP4, board.GP5)
keyboard = Keyboard(usb_hid.devices)
consumer = ConsumerControl(usb_hid.devices)
last_position = encoder.position

while True:
    event = keys.events.get()

    if event and event.pressed:
        if event.key_number < 4:
            keyboard.send(*KEY_BINDINGS[event.key_number])
        else:
            consumer.send(ConsumerControlCode.PLAY_PAUSE)

    position = encoder.position
    if position != last_position:
        if position > last_position:
            consumer.send(ConsumerControlCode.VOLUME_INCREMENT)
        else:
            consumer.send(ConsumerControlCode.VOLUME_DECREMENT)
        last_position = position

    time.sleep(0.01)
