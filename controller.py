# CORNER COMPASS
# Team: Barack, Sha, Rehan, Aiden
# controller.py -- input and game loop -- Rehan

import asyncio
import time
import pygame

from model import Othello
from view import View, CORNERS

NAMES = {'B': 'Black', 'W': 'White'}


class Controller:
    def __init__(self, black=None, white=None):
        pygame.init()
        self.view = View()
        self.clock = pygame.time.Clock()
        self.players = {'B': black, 'W': white}
        self.running = True
        self.job = None
        self.title = ''
        self.reset()

    def reset(self):
        if self.job:
            self.job.cancel()
        self.job = None
        self.game = Othello()
        self.moves = self.game.get_legal_moves()
        self.last_move = None
        self.note = ''
        self.delay = 0.4
        self.started = 0

    def play(self, move):
        mover = self.game.turn
        self.game.make_move(*move)
        self.last_move = move
        self.note = ''
        self.delay = 0.4
        if move in CORNERS:
            self.note = NAMES[mover] + ' took a corner'

    def human_turn(self):
        return self.players[self.game.turn] is None and bool(self.moves)

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.running = False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    self.running = False
                elif e.key == pygame.K_r:
                    self.reset()
            elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                cell = self.view.cell_at(e.pos)
                if self.human_turn() and cell in self.moves:
                    self.play(cell)
                    self.moves = []

    def update(self):
        game = self.game
        if game.is_terminal():
            self.moves = []
            return

        self.moves = game.get_legal_moves()
        if not self.moves:
            self.note = NAMES[game.turn] + ' has no move, passed'
            self.delay = 1.5
            game.pass_turn()
            self.moves = game.get_legal_moves()

        bot = self.players[game.turn]
        if bot is None:
            return

        if self.job is None:
            self.job = asyncio.create_task(bot.choose_move(game))
            self.started = time.time()
        elif self.job.done() and time.time() - self.started >= self.delay:
            move = self.job.result()
            self.job = None
            self.play(move)

    def set_title(self):
        game = self.game
        black, white = game.get_score()
        if game.is_terminal():
            winner = game.check_winner()
            result = 'Draw' if winner == 'Draw' else NAMES[winner] + ' wins'
            text = f'{result} {black}-{white} | R to restart'
        elif self.note:
            text = self.note
        elif self.job:
            text = 'thinking...'
        else:
            text = f'your move | Black {black} - White {white}'
        text = 'Corner Compass | ' + text
        if text != self.title:
            self.title = text
            pygame.display.set_caption(text)

    async def run(self):
        while self.running:
            self.handle_events()
            self.update()
            hints = self.moves if self.human_turn() else []
            self.view.draw(self.game, hints, self.last_move)
            self.set_title()
            self.clock.tick(60)
            await asyncio.sleep(0)
        pygame.quit()
