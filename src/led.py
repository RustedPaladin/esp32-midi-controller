from machine import Pin # type: ignore
from neopixel import NeoPixel  # type: ignore
from src.logger_utils import log

class NeoLED:
    def __init__(self):
        self.np = NeoPixel(Pin(48), 1)
        self.red = (70, 0, 0)
    
    def set_color(self, color: tuple[int], color_name = None):
        if color_name == None:
            self.np[0] = color
            log(f'{color}', 'LED COLOR')
        elif color_name == 'red':
            self.np[0] = self.red
            log('RED', 'LED COLOR')
        self.np.write()