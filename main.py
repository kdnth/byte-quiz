from src.answer import get_answer
from src.byte import random_byte
from src.grade import Grade
from src.result import Result
import sys
    
def main(isolate_nibble=1):
    total_questions = 0
    score = 0
    while True:
        try:
            byte = random_byte(isolate_nibble)
            user_answer = get_answer(byte)
            result = Result(byte, user_answer)
            if result.passed:
                score += 1
            total_questions += 1
            grade = Grade(total_questions, score)
            print(f"{result}")
            print(f"{grade:f} | {grade:p}")
        except KeyboardInterrupt:
            print(f"---\nFINAL: {grade:f} | {grade:p}")
            sys.exit()

if __name__ == "__main__":
    main()