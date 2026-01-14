from rich.table import Table
from rich.console import Console
from rich.text import Text
from .grid import Grid

class Display():
    def __init__(self, grid: Grid):
        self.grid = grid
        self.console = Console()

    def print_grid(self):
        table = Table(title='grid')
        table.add_column('',width=1, justify='center')
        table.add_column('1', width=3, justify='center')
        table.add_column('2', width=3, justify='center')
        table.add_column('3', width=3, justify='center')

        table.add_row('a', self.grid.get_symbol('a1'), self.grid.get_symbol('a2'), self.grid.get_symbol('a3'))
        table.add_row('b', self.grid.get_symbol('b1'), self.grid.get_symbol('b2'), self.grid.get_symbol('b3'))
        table.add_row('c', self.grid.get_symbol('c1'), self.grid.get_symbol('c2'), self.grid.get_symbol('c3'))

        self.console.print(table)

    def print_play(self, player):
        text = Text("Enter position to play for player ")
        text.append(f"{player}", style='bold magenta')
        self.console.print(text)

    def print_invalid(self, text):
        text = Text("Invalid position ")
        text.append(f"{text}", style='bold magenta')
        text.append(f". Positions are a1, a2, a3, b1, etc")
        self.console.print(text)

    def print_occupied(self, text):
        text = Text("Invalid position ")
        text.append(f"{text}", style='bold magenta')
        text.append(f". Position is already occupied")
        self.console.print(text)

    def print_even(self):
        text = Text("Game finished as a draw")
        self.console.print(text)

    def print_victory(self, player):
        text = Text("Player ")
        text.append(f"{player}", style='bold magenta')
        text.append(f" won the game")
        self.console.print(text)