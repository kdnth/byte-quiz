from textual.app import ComposeResult
from textual.containers import Grid
from textual.screen import ModalScreen
from textual.widgets import Footer, Header, Label, Button

class StartScreen(ModalScreen[bool]):
    """Screen that appears on app start."""
    def compose(self) -> ComposeResult:
        yield Grid(
            Label("Welcome to ByteQuiz!", id="welcome"),
            Button("Start Quiz", variant="primary", id="start"),
            Button("Quit", variant="error", id="quit"),
            id="start_screen"
        )
        yield Header()
        yield Footer(compact=True)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "start":
            self.dismiss(True)
        else:
            self.dismiss(False)