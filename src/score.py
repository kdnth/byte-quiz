from textual.app import ComposeResult
from textual.widget import Widget

from textual.reactive import reactive
from textual.widgets import Label

class Score(Widget): # Child of Quiz
    score = reactive(0)
    total = reactive(0)
    max_questions = reactive(15)
    def compose(self) -> ComposeResult:
        yield Label(self.get_score_text(), id="score-label")
    
    def get_score_text(self) -> str:
        return f"{self.total}/{self.max_questions} | Score: {self.current_percentage():.2f}%"
    
    def current_percentage(self):
        return 0.00 if self.total == 0 else ((self.score / self.total) * 100)
    
    def watch_score(self, score_value: int) -> None:
        self.update_display()
    
    def watch_total(self, total_value: int) -> None:
        self.update_display()
    
    def update_display(self) -> None:
        try:
            self.query_one("#score-label", Label).update(self.get_score_text())
        except:
            pass