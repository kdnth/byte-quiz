class Grade:
    def __init__(self, total_questions, score):
        self.total_questions = total_questions
        self.score = score
    def __format__(self, format_spec):
        if format_spec == 'p':
            return f"{((self.score/self.total_questions)*100):.2f}%"
        elif format_spec == 'f':
            return f"{self.score}/{self.total_questions}"