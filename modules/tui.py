from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Digits, Static
from modules.timer import TimerWatch

# clock = TimerWatch(2)
title_art = r"""
░▒█▀▀▄░▒█▀▀▀░▒█░░▒█░▒█▀▀▀░▒█▀▀▀█░▒█▀▀▄░▒█░▒█░▒█▀▀▀█
░▒█░▒█░▒█▀▀▀░░▒█▒█░░▒█▀▀░░▒█░░▒█░▒█░░░░▒█░▒█░░▀▀▀▄▄
░▒█▄▄█░▒█▄▄▄░░░▀▄▀░░▒█░░░░▒█▄▄▄█░▒█▄▄▀░░▀▄▄▀░▒█▄▄▄█
"""

class Devfocus(App) :
    BINDINGS = [("q", "quit", "Quit Devfocus")]
    show_bindings = False
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(title_art)
        yield Static("NEW POMODRO       =>  n")
        yield Static("HISTORY           =>  h")
        yield Static("QUIT              =>  q")
        yield Static("COMMAND PALETTE   => CTRL+p")
