from textual import on
from textual.app import ComposeResult
from textual.message import Message
from textual.widget import Widget

from .result import Result
from .byte import random_byte
from textual.reactive import reactive
from textual.widgets import Button, Footer, Header, Input, Label
from textual.screen import Screen
from textual.containers import Grid
from .score import Score

class Question(Widget): # Child of Quiz
    class UpdateScore(Message):
        """Sends question grade to Quiz"""
        def __init__(self, passed):
            self.passed = passed
            super().__init__()

    class UpdateTotal(Message):
        def __init__(self):
            super().__init__()

    class NextQuestion(Message):
        def __init__(self):
            super().__init__()

    def __init__(self, rig_mode, classes):
        self.rig_mode = rig_mode
        self.byte = random_byte(rig_mode=self.rig_mode)
        super().__init__(classes=classes)

    def compose(self):
        yield Grid(
            Label(f"{self.byte}", id="byte_question"),
            Input(
                placeholder="Enter answer...",
                restrict=r"[0-9]*",
                id="byte_answer"),
                id="quiz_question"
            )

    @on(Input.Submitted)
    def handle_answer(self, event: Input.Submitted) -> None:
        value = self.query_one("#byte_answer").value
        int_value = int(value)
        result = Result(self.byte, int_value)
        result_label = Label(f"{result}", classes="res-passed" if result.passed else "res-failed", id="result")
        self.post_message(self.UpdateScore(result.passed))
        self.post_message(self.UpdateTotal())
        self.mount(
            result_label,
            Button(f"Next", id="next_button"))
        

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "next_button":
            self.post_message(self.NextQuestion())

    def correct_answer(self, value):
        if value == self.byte.value:
            return True
        return False

class Quiz(Widget):
    def __init__(self, rig_mode: str, id: str):
        self.rig_mode = rig_mode
        super().__init__(id=id)
    class LastQuestion(Message):
        """Posted after last question"""
        def __init__(self):
            super().__init__()

    def compose(self) -> ComposeResult:
        yield Score(id="score")
        yield Question(rig_mode=self.rig_mode, classes="current")
    
    def on_question_update_score(self, message: Question.UpdateScore):
        if message.passed:
            self.query_one(Score).score += 1
        else:
            pass

    def on_question_update_total(self, message: Question.UpdateTotal):
        score = self.query_one("#score") 
        score.total += 1
        if score.total == score.max_questions:
            self.post_message(self.LastQuestion())

    def on_question_next_question(self, message: Question.NextQuestion):
        current_question = self.query_one(".current", Question)
        current_question.add_class("hidden")
        current_question.add_class("last")
        current_question.remove_class("current")
        self.mount(Question(rig_mode=self.rig_mode, classes="current"))

class QuizScreen(Screen):
    def __init__(self, rig_mode):
        self.rig_mode = rig_mode
        super().__init__()

    def compose(self):
        yield Header(name="ByteQuiz")
        yield Footer(compact=True)
        yield Quiz(rig_mode=self.rig_mode, id="quiz")