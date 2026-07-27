from textual.app import App, ComposeResult
from textual.containers import Center, CenterMiddle, Vertical, VerticalGroup, Middle
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Digits, Static, Label
from modules.timer import TimerWatch

# clock = TimerWatch(2)
title_art = r"""
     ██████╗ ██╗████████╗██████╗  ██████╗ ███╗   ███╗ ██████╗ 
    ██╔════╝ ██║╚══██╔══╝██╔══██╗██╔═══██╗████╗ ████║██╔═══██╗
    ██║  ███╗██║   ██║   ██████╔╝██║   ██║██╔████╔██║██║   ██║
    ██║   ██║██║   ██║   ██╔═══╝ ██║   ██║██║╚██╔╝██║██║   ██║
    ╚██████╔╝██║   ██║   ██║     ╚██████╔╝██║ ╚═╝ ██║╚██████╔╝
     ╚═════╝ ╚═╝   ╚═╝   ╚═╝      ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ 
"""

class New_pomo(Screen):
    BINDINGS = [("escape", "app.pop_screen", "Close the New Pomodro screen")]
    art = r"""
    ███╗   ██╗███████╗██╗    ██╗    ███████╗███████╗███████╗███████╗██╗ ██████╗ ███╗   ██╗
    ████╗  ██║██╔════╝██║    ██║    ██╔════╝██╔════╝██╔════╝██╔════╝██║██╔═══██╗████╗  ██║
    ██╔██╗ ██║█████╗  ██║ █╗ ██║    ███████╗█████╗  ███████╗███████╗██║██║   ██║██╔██╗ ██║
    ██║╚██╗██║██╔══╝  ██║███╗██║    ╚════██║██╔══╝  ╚════██║╚════██║██║██║   ██║██║╚██╗██║
    ██║ ╚████║███████╗╚███╔███╔╝    ███████║███████╗███████║███████║██║╚██████╔╝██║ ╚████║
    """

    CSS = '''
        #head {
            text-align: center;
            color: aqua;
        }

        #box1 {
            border: double cyan;
        }

        #box2 {
            width: 135;
            height: 28;
            border: dashed cyan;
        }
    '''
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id = "box1"):
            yield Static(self.art, id = "head")
            with Center():
                with Vertical(id = "box2"):
                    yield Static("\n   [cyan][b]│[/]  [green][b]PROJECT PATH[/]")

class GITPomo(App) :
    SCREENS = {"np": New_pomo}
    BINDINGS = [("q", "quit", "Quit Devfocus"), ("n", "push_screen('np')", "Open New Pomodro Screen")]
    show_bindings = False

    CSS = '''
        #entrance {
            text-align: center;
            color: aqua;
        }

        #hist {
            text-align: center;
            color: green;
            text-style: bold;
        }

        #new {
            text-align: center;
            color: green;
            text-style: bold;
        }

        #quit {
            text-align: center;
            color: green;
            text-style: bold;
        }

        #cmd {
            text-align: center;
            color: green;
            text-style: bold;
        }

        #menu {
            border: double cyan;
        }
    '''
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id = "menu"):
            with Center():
                yield Static(title_art, id = "entrance")
                yield Static("\nNEW POMODRO       =>  n", id = "new")
                yield Static("HISTORY           =>  h", id = "hist")
                yield Static("QUIT              =>  q", id = "quit")
                yield Static("    COMMAND PALETTE   => Ctrl+p", id = "cmd")
