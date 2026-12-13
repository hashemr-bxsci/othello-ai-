# CORNER COMPASS
# Team: Barack, Sha, Rehan, Aiden
# main.py -- start here -- all of us

import asyncio

from controller import Controller
from agent import MinimaxBot


async def main():
    game = Controller(black=None, white=MinimaxBot(depth=3))
    await game.run()


asyncio.run(main())
