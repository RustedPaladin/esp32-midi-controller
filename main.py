from time import sleep
sleep(3) # delay for the repl to have time to connect before actual execution starts

from machine import Pin, ADC, PWM # type: ignore
from src.logger_utils import log
from src.adc import Knob
from src.led import NeoLED

# init knobs
diff = 1/128
knobs: list[Knob] = []

for n in range(4, 14):
    knob = Knob(
        adc = ADC(Pin(n)),
        diff=diff,
        pin_n=n
    )
    knobs.append(knob)

# init LED
LED = NeoLED()

# read knobs loop
while True:
    for knob in knobs:
        value = knob.read_change()
        if value is not None:
            log(f'{value}', f'KNOB {knob.pin_n}')
            
            color = (value*2, 255-(value*2), value*2)
            LED.set_color(color)    
    sleep(0.01)




