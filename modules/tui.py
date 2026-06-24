from textual.app import App, ComposeResult
from textual.widgets import Header, Footer

class Devfocus(App) :
    BINDINGS = [("q", "quit", "Quit Devfocus")]
    def compose(self) -> ComposeResult:
       yield Header()
       yield Footer()

tui = Devfocus()
tui.run()
