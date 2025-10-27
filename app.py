from textual import work
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header
import sys
from src.quit import QuitScreen
from src.quiz import QuizScreen
from src.start import StartScreen

class QuizApp(App):
    CSS_PATH = "app.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode"),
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

    @work
    async def on_mount(self) -> None:
        if await self.push_screen_wait(
            StartScreen()
        ):
            self.push_screen("quiz")
        else:
            self.action_request_quit()
        

app = QuizApp()
app.run()