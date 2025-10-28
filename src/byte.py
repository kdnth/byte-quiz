import random
class ByteArrayError(Exception):
    LEN_MSG = "Byte array must have exactly 8 characters."
    VAL_MSG = "Byte array must consist of exclusively zeros and ones."
    pass

class Byte:
    PLACE_VALS = [128, 64, 32, 16, 8, 4, 2, 1]
    POWER_PLACE_VALS = ['2^7', '2^6', '2^5', '2^4', '2^3', '2^2', '2^1', '2^0']

    def __init__(self, array:list):
        if len(array) != 8:
            raise ByteArrayError(ByteArrayError.LEN_MSG)
        self.array = array
    
    @property
    def real_array(self):
        return [(bit * place_value) for bit, place_value in zip(self.array, self.PLACE_VALS)]
    
    @property
    def value(self):
        return sum(self.real_array)

    def justify(self, use_powers=False):
        if not use_powers:
            return " + ".join([f"({bit} * {place_value})" for bit, place_value in zip(self.array, self.PLACE_VALS)]) + f" = {self.value}"
        else:
            return " + ".join([f"({bit} * ({power} = {place_value}))" for bit, place_value, power in zip(self.array, self.PLACE_VALS, self.POWER_PLACE_VALS)]) + f" = {self.value}"

    def __str__(self):
        return f"{"".join(map(str, self.array[0:4]))} {"".join(map(str, self.array[4:]))}"

def random_nibble(rigged=False):
    return [random.randint(0,1) for i in range(4)] if not rigged else [0,0,0,0]

def generate_byte_array(rig_msb_nibble=False, rig_lsb_nibble=False) -> list:
    msb_nibble = random_nibble(rig_msb_nibble)
    lsb_nibble = random_nibble(rig_lsb_nibble)
    return [*msb_nibble, *lsb_nibble]

def random_byte(rig_mode) -> Byte:
    if rig_mode == "MSB":
        return Byte(generate_byte_array(rig_msb_nibble=True))
    elif rig_mode == "LSB":
        return Byte(generate_byte_array(rig_lsb_nibble=True))
    else:
        return Byte(generate_byte_array())