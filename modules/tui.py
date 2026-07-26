from textual.app import App, ComposeResult
from textual.containers import Center, CenterMiddle, VerticalGroup, Middle
from textual.widgets import Header, Footer, Button, Digits, Placeholder, Static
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

class GITPomo(App) :
    BINDINGS = [("q", "quit", "Quit Devfocus")]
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
            width: 50;
            height: auto;
        }
    '''
    def compose(self) -> ComposeResult:
        yield Header()
        with CenterMiddle():
            yield Static(title_art, id = "entrance")
            yield Static("\nHISTORY           =>  h", id = "hist")
            yield Static("QUIT              =>  q", id = "quit")
            yield Static("    COMMAND PALETTE   => Ctrl+p", id = "cmd")
