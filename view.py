# CORNER COMPASS
# Team: Barack, Sha, Rehan, Aiden
# view.py -- drawing -- Sha

import pygame
from model import SIZE

CELL = 72
MARGIN = 32
BOARD = CELL * SIZE
WINDOW = BOARD + MARGIN * 2

GRAY = (128, 128, 128)
GREEN = (0, 128, 0)
CORNER = (0, 110, 0)
INK = (0, 0, 0)
CHALK = (255, 255, 255)
RING = (100, 100, 100)
LAST = (190, 40, 40)

CORNERS = [(0, 0), (0, 7), (7, 0), (7, 7)]


class View:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW, WINDOW))

    def center(self, r, c):
        return (MARGIN + c * CELL + CELL // 2,
                MARGIN + r * CELL + CELL // 2)

    def cell_at(self, pos):
        x, y = pos
        c = (x - MARGIN) // CELL
        r = (y - MARGIN) // CELL
        if 0 <= r < SIZE and 0 <= c < SIZE:
            return (r, c)
        return None

    def draw(self, game, hints, last_move):
        self.screen.fill(GRAY)
        pygame.draw.rect(self.screen, GREEN, (MARGIN, MARGIN, BOARD, BOARD))

        for r, c in CORNERS:
            pygame.draw.rect(self.screen, CORNER,
                             (MARGIN + c * CELL, MARGIN + r * CELL, CELL, CELL))

        for i in range(SIZE + 1):
            p = MARGIN + i * CELL
            pygame.draw.line(self.screen, INK, (p, MARGIN), (p, MARGIN + BOARD), 2)
            pygame.draw.line(self.screen, INK, (MARGIN, p), (MARGIN + BOARD, p), 2)

        radius = int(CELL * 0.42)
        for r, c in hints:
            pygame.draw.circle(self.screen, RING, self.center(r, c), radius, 4)

        for r in range(SIZE):
            for c in range(SIZE):
                spot = game.board[r][c]
                if spot == ' ':
                    continue
                color = INK if spot == 'B' else CHALK
                pygame.draw.circle(self.screen, color, self.center(r, c), radius)

        if last_move:
            pygame.draw.circle(self.screen, LAST, self.center(*last_move), 5)

        pygame.display.flip()
