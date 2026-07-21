from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Label

class DevFocus(App):
    """ This creates a subclass StopWatch of the App class"""
    BINDINGS = [("d", "toggle_dark", "Toggle Dark Mode"), ("q", "quit", "Quit the TUI App")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Hello World")
        yield Footer()

    def action_toggle_dark(self) -> None:
        self.theme = (
                "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

app = DevFocus()
app.run()
