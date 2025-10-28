from textual.reactive import reactive
from textual.app import ComposeResult
from textual.containers import Grid
from textual.message import Message
from textual.screen import ModalScreen
from textual.widgets import Footer, Header, Label, Button, RadioButton, RadioSet
class StartScreen(ModalScreen):
    """Screen that appears on app start."""
    class StartMessage(Message):
        def __init__(self, rig_mode: str):
            self.rig_mode = rig_mode
            super().__init__()
    class QuitMessage(Message):
        def __init__(self):
            super().__init__()

    
    def compose(self) -> ComposeResult:
        yield Grid(
            Label("Welcome to ByteQuiz!", id="welcome"),
            Button("Start Quiz", variant="primary", id="start"),
            Button("Quit", variant="error", id="quit"),
            Label("Rig nibble (always 0000): ", id="rig-question"),
            RadioSet(RadioButton("MSB", id="msb-radio", name="MSB"), RadioButton("LSB", id="lsb-radio", name="LSB"), id="rig-radio"),
            id="start_screen"
        )
        yield Header()
        yield Footer(compact=True)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "start":
            pressed_radio = self.query_one("#rig-radio", RadioSet).pressed_button
            rig_mode = pressed_radio.name if pressed_radio else "Normal"
            self.post_message(self.StartMessage(rig_mode))
            self.dismiss()
        else:
            self.post_message(self.QuitMessage())
            self.dismiss()