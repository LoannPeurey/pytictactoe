import string
REF_TO_INDEX = {'a1': (0,0), 'a2': (0,1), 'a3': (0,2),
                'b1': (1,0), 'b2': (1,1), 'b3': (1,2),
                'c1': (2,0), 'c2': (2,1), 'c3': (2,2),}

class Grid():
    def __init__(self):
        self.grid = [[None, None, None],
                     [None, None, None],
                     [None, None, None]]

    def add_symbol(self, reference, symbol):
        index = REF_TO_INDEX[reference]
        self.grid[index[0]][index[1]] = symbol

    def get_symbol(self, reference):
        ind = REF_TO_INDEX[reference]
        return self.grid[ind[0]][ind[1]]

    def is_winning(self):
        for i in range(3):
            if (self.grid[i][0] is not None) and (self.grid[i][0] == self.grid[i][1] == self.grid[i][2]):
                return (string.ascii_lowercase[i], self.grid[i][0])
            #print(self.grid[i][0], self.grid[i][1], self.grid[i][2])
        for i in range(3):
            if (self.grid[0][i] is not None) and (self.grid[0][i] == self.grid[1][i] == self.grid[2][i]):
                return (i, self.grid[0][i])
        if (self.grid[0][0] is not None) and (self.grid[0][0] == self.grid[1][1] == self.grid[2][2]):
            return ('<', self.grid[0][0])
        if (self.grid[0][2] is not None) and (self.grid[0][2] == self.grid[1][1] == self.grid[2][0]):
            return ('<', self.grid[2][0])
        return None

    def is_full(self):
        for i in range(len(self.grid)):
            for j in range(len(self.grid[0])):
                if self.grid[i][j] is None:
                    return False
        return True