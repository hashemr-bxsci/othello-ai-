# CORNER COMPASS
# Team: Barack, Sha, Rehan, Aiden
# agent.py -- minimax bot -- Aiden

import asyncio
import copy
import math

WEIGHTS = [
    [100, -20,  10,   5,   5,  10, -20, 100],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [ 10,  -2,   1,   1,   1,   1,  -2,  10],
    [  5,  -2,   1,   0,   0,   1,  -2,   5],
    [  5,  -2,   1,   0,   0,   1,  -2,   5],
    [ 10,  -2,   1,   1,   1,   1,  -2,  10],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [100, -20,  10,   5,   5,  10, -20, 100],
]


class MinimaxBot:
    def __init__(self, depth=3):
        self.depth = depth
        self.nodes = 0

    async def choose_move(self, game):
        sim = copy.deepcopy(game)
        sim.history.clear()
        me = sim.turn
        moves = sim.get_legal_moves()
        if not moves:
            return None

        self.nodes = 0
        best_move = moves[0]
        best = -math.inf
        for move in moves:
            sim.make_move(*move)
            score = self.search(sim, self.depth - 1, best, math.inf, me)
            sim.undo_move()
            if score > best:
                best = score
                best_move = move
            await asyncio.sleep(0)
        return best_move

    def evaluate(self, game, me):
        you = game.other(me)
        mine = len(game.get_legal_moves(me))
        theirs = len(game.get_legal_moves(you))

        black, white = game.get_score()
        diff = black - white if me == 'B' else white - black
        if mine == 0 and theirs == 0:
            return diff * 1000

        spots = 0
        for r in range(8):
            for c in range(8):
                if game.board[r][c] == me:
                    spots += WEIGHTS[r][c]
                elif game.board[r][c] == you:
                    spots -= WEIGHTS[r][c]
        return spots + 5 * (mine - theirs) + diff

    def search(self, game, depth, alpha, beta, me):
        self.nodes += 1
        if depth <= 0:
            return self.evaluate(game, me)

        moves = game.get_legal_moves()
        if not moves:
            if not game.get_legal_moves(game.other(game.turn)):
                return self.evaluate(game, me)
            game.pass_turn()
            score = self.search(game, depth - 1, alpha, beta, me)
            game.undo_move()
            return score

        if game.turn == me:
            best = -math.inf
            for move in moves:
                game.make_move(*move)
                best = max(best, self.search(game, depth - 1, alpha, beta, me))
                game.undo_move()
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
            return best

        best = math.inf
        for move in moves:
            game.make_move(*move)
            best = min(best, self.search(game, depth - 1, alpha, beta, me))
            game.undo_move()
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best
