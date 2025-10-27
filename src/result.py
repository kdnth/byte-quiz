from .byte import Byte
from random import choice

class Result:
    def __init__(self, byte: Byte, user_answer: int):
        self.byte = byte
        self.user_answer = user_answer
        self.passed = self.byte.value == self.user_answer
    
    def __str__(self):
        if self.passed:
            return f"✅ {choice(["Well done!", "Nice!", "Good job!", "Correct!"])}"
        else:
            return f"❌ Not quite.\n{self.byte.justify()}"

def get_result(byte, answer):
    if byte.value == answer:
        return True
    else:
        return False