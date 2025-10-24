from .byte import Byte

def get_answer(byte):
    while True:
        user_answer = input(f"{byte}: ").strip()
        if not user_answer.isnumeric():
            print("Please enter a numeric answer.")
        else:
            return int(user_answer)