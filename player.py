from constants import *

class Player(CircleShape):
    def __init__(int x, int y):
        super().__init__(x, y, PLAYER_RADIUS)
