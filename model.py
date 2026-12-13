# CORNER COMPASS
# Team: Barack, Sha, Rehan, Aiden
# model.py -- board and rules -- Barack

SIZE = 8
DIRS = [(-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)]


class Othello:
    def __init__(self):
        self.board = [[' '] * SIZE for _ in range(SIZE)]
        self.board[3][3] = self.board[4][4] = 'W'
        self.board[3][4] = self.board[4][3] = 'B'
        self.turn = 'B'
        self.history = []

    def other(self, player):
        return 'W' if player == 'B' else 'B'

    def on_board(self, r, c):
        return 0 <= r < SIZE and 0 <= c < SIZE

    def line_flips(self, r, c, dr, dc, player):
        found = []
        r += dr
        c += dc
        while self.on_board(r, c):
            spot = self.board[r][c]
            if spot == self.other(player):
                found.append((r, c))
            elif spot == player:
                return found
            else:
                return []
            r += dr
            c += dc
        return []

    def get_flips(self, r, c, player):
        if self.board[r][c] != ' ':
            return []
        flips = []
        for dr, dc in DIRS:
            flips += self.line_flips(r, c, dr, dc, player)
        return flips

    def get_legal_moves(self, player=None):
        player = player or self.turn
        moves = []
        for r in range(SIZE):
            for c in range(SIZE):
                if self.board[r][c] != ' ':
                    continue
                for dr, dc in DIRS:
                    if self.line_flips(r, c, dr, dc, player):
                        moves.append((r, c))
                        break
        return moves

    def make_move(self, r, c):
        flips = self.get_flips(r, c, self.turn)
        if not flips:
            return False
        self.board[r][c] = self.turn
        for fr, fc in flips:
            self.board[fr][fc] = self.turn
        self.history.append((self.turn, r, c, flips))
        self.turn = self.other(self.turn)
        return True

    def pass_turn(self):
        self.history.append((self.turn, None, None, []))
        self.turn = self.other(self.turn)

    def undo_move(self):
        player, r, c, flips = self.history.pop()
        if r is not None:
            self.board[r][c] = ' '
            for fr, fc in flips:
                self.board[fr][fc] = self.other(player)
        self.turn = player

    def get_score(self):
        black = sum(row.count('B') for row in self.board)
        white = sum(row.count('W') for row in self.board)
        return black, white

    def is_terminal(self):
        if self.get_legal_moves('B'):
            return False
        return not self.get_legal_moves('W')

    def check_winner(self):
        if not self.is_terminal():
            return None
        black, white = self.get_score()
        if black == white:
            return 'Draw'
        return 'B' if black > white else 'W'
