from machine import ADC #type: ignore


class Knob:
    adc: ADC
    value: int
    diff: float
    pin_n: int

    def __init__(self, adc: ADC, diff: float, pin_n: int):
        """
        :param diff: Description
        :type diff: float between 0 and 1
        """

        self.adc = adc
        self.value = 0
        self.diff = diff
        self.pin_n = pin_n

    def read_change(self) -> int | None:
        """
        Returns new value if the knob has been changed by a fraction greater than diff
        Else returns None
        
        :return: int between 0 and 127 or None
        :rtype: int | None
        """

        new_value = self.adc.read_u16()
        change = abs(new_value-self.value)
        
        if change / 65535 > self.diff:
            self.value = new_value
            return int(self.value * 127 / 65535)
        else:
            return None
        

        # store value for pin
        # read value
        # check for difference
        # if difference is great enough store new value