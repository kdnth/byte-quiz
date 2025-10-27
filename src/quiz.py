from .byte import random_byte
from textual.validation import Integer, Function
from textual.widgets import Footer, Header, Input, Label
from textual.screen import Screen
from textual.containers import HorizontalGroup


class Question(Label):
    pass

class Answer(Input):
    pass

class QuizScreen(Screen):
    def compose(self):
        yield HorizontalGroup(
            Question(f"{random_byte()}"),
            Input(
            placeholder="Enter answer...",
            validators=[Integer()]
            )
        )
        yield Header(name="ByteQuiz")
        yield Footer(compact=True)