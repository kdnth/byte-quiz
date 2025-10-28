from textual import work
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, RadioSet
import sys
from src.quit import QuitScreen
from src.quiz import Quiz, QuizScreen
from src.start import StartScreen

class QuizApp(App):
    CSS_PATH = "app.tcss"
    BINDINGS = [("ctrl+d", "toggle_dark", "Toggle dark mode"),
                ("ctrl+q", "request_quit", "Quit app"),
                ]

    SCREENS = {"start": StartScreen, "quiz": QuizScreen, "quit": QuitScreen}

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
        self.push_screen(StartScreen())

    def on_start_screen_start_message(self, message: StartScreen.StartMessage) -> None:
        rig_mode = message.rig_mode
        self.push_screen(QuizScreen(rig_mode=rig_mode))
        print(f"Switched to Quiz Screen with rig mode: {rig_mode}")
    
    def on_start_screen_quit_message(self, message: StartScreen.QuitMessage) -> None:
        print("Requesting to quit...")
        self.action_request_quit()

        

app = QuizApp()
app.run()