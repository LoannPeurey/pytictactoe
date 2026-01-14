from .grid import Grid, REF_TO_INDEX
from .display import Display

class Game():
    def __init__(self):
        self.grid = Grid()
        self.display = Display(self.grid)
        self.current_player = 'X'

    def run(self):
        winner = None
        playable = True

        self.display.print_grid()

        while winner is None and playable:
            self.display.print_play(self.current_player)
            played = input()
            while not self._validate_input(played):
                played = input()

            self.grid.add_symbol(played, self.current_player)

            self.display.print_grid()

            winner = self.grid.is_winning()
            playable = not self.grid.is_full()

            if self.current_player == 'X':
                self.current_player = 'O'
            else:
                self.current_player = 'X'

        if winner is not None:
            self.display.print_victory(winner[1])
        else:
            self.display.print_even()

    def _validate_input(self, input):
        if input not in REF_TO_INDEX:
            self.display.print_invalid(input)
            return False
        if self.grid.get_symbol(input) is not None:
            self.display.print_occupied(input)
            return False
        return True