from textual.app import App, ComposeResult
from textual.containers import Center, Horizontal, Vertical 
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Digits, Static, Label, Input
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

        Input {
            border: heavy cyan;
            width: 125;
        }

        .subtitle {
            color: grey;
        }

        .button {
            border: solid cyan;
        }

        #foucs {
            display: block;
        }
    '''
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id = "box1"):
            yield Static(self.art, id = "head")

            with Center():
                with Vertical(id = "box2"):
                    yield Static("\n    [cyan][b]│[/]  [green][b]PROJECT PATH[/]\n")
                    with Center():
                        yield Input()
                    yield Static("\n    Path to your Local Git Repository.", classes = "subtitle")
                    
                    yield Static("\n    [cyan][b]│[/]  [green][b]SESSION GOAL[/]\n")
                    with Center():
                        yield Input()
                    yield Static("\n    What do you want to achieve in this session?", classes = "subtitle")

                    yield Static("\n    [cyan][b]│[/]  [green][b]FOCUS DURATION[/]\n")
                    yield Horizontal(
                            Button("25 mins", classes = "button"),
                            Button("50 mins", classes = "button"),
                            Button("75 mins", classes = "button"),
                            Button("Custom", classes = "button"),
                            id = "focus"
                    )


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
