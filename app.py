from textual.app import App, ComposeResult
from textual.widgets import Footer, Header
import sys
from src.quit import QuitScreen
from src.quiz import QuizScreen

class QuizApp(App):
    CSS_PATH = "app.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode"),
                ("q", "request_quit", "Quit app"),
                ]

    SCREENS = {"quiz": QuizScreen, "quit": QuitScreen}

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

    def action_request_quit(self) -> None:
        def check_quit(quit: bool | None) -> None:
            if quit:
                self.exit()
        self.push_screen("quit", check_quit)

    def on_mount(self) -> None:
        self.push_screen("quiz")    
        

app = QuizApp()
app.run()