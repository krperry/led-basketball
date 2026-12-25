"""Draws the court, its lights and its numbers."""
import pygame

import classic
from game import (COLUMNS, FLIGHT, HOOP, LEVELS, LIVE, LOOSE, METER, READY,
                  ROWS, SHOW, THREE_POINT, distance, right_power)
from panel import BLACK, BOARD, RED, WHITE, YELLOW, Panel

BLUE, GREEN = (90, 170, 255), (80, 230, 140)
STEP = 88                                    # between two lights
MIDDLE_X, BOTTOM = 560, 640
# Each defender has its own shape as well as its own colour.
SHAPES = (("frame", BLUE), ("ring", GREEN), ("open diamond", (230, 130, 255)))


def spot(place: tuple) -> tuple[int, int]:
    """Where a square of the court is in the picture."""
    return (round(MIDDLE_X + (place[0] - 3) * STEP),
            round(BOTTOM - place[1] * STEP))


class Court(Panel):
    CASE = (112, 58, 30)
    TRIM = (240, 180, 110)

    def draw(self, surface, game) -> None:
        self.scoreboard(surface, game)
        self.lines(surface, game.rules.three_points)
        for x in range(COLUMNS):
            for y in range(ROWS):
                self.light(surface, spot((x, y)), "off")
        for number, defender in enumerate(game.defenders):
            shape, color = SHAPES[number]
            self.light(surface, spot(defender.place), shape, color, 22)
            if defender.reach > 0:
                x, y = spot(defender.place)
                self.text(surface, "!", (x, y), 40, YELLOW)
        self.light(surface, spot(game.place), "dot", RED, 20)
        self.ball(surface, game)
        self.meter(surface, game)
        if not game.rules.endless:
            self.window(surface, (160, 300), "SHOT CLOCK",
                        f"{int(game.shot_clock + 0.99):02d}", 34)

    def scoreboard(self, surface, game) -> None:
        if game.rules.endless:
            self.text(surface, "PRACTICE", (600, 72), 46)
            return
        left = int(game.clock + 0.99)
        self.window(surface, (250, 24), "HOME", f"{game.scores[0]:3d}", 28)
        self.window(surface, (510, 24), "TIME",
                    f"{left // 60}:{left % 60:02d}", 28)
        self.window(surface, (700, 24), "QUARTER", str(game.quarter), 28)
        self.window(surface, (950, 24), "VISITOR",
                    f"{game.scores[1]:3d}", 28)
        x = 130 if game.team == 0 else 1070      # who has the ball
        self.light(surface, (x, 72), "right" if game.team == 0 else "left",
                   YELLOW, 16)

    def lines(self, surface, threes) -> None:
        color = WHITE if self.contrast else (170, 120, 80)
        x, y = spot(HOOP)
        court = pygame.Rect(0, 0, STEP * COLUMNS, STEP * ROWS + 50)
        court.midbottom = MIDDLE_X, BOTTOM + STEP // 2
        pygame.draw.rect(surface, color, court, 3)
        pygame.draw.rect(surface, color,
                         (x - STEP * 1.5, court.y, STEP * 3, STEP * 2), 2)
        pygame.draw.line(surface, WHITE, (x - 50, y - 26), (x + 50, y - 26),
                         6)
        self.light(surface, (x, y), "ring", YELLOW, 20)
        if threes:                               # a dot on each far square
            for column in range(COLUMNS):
                for row in range(ROWS):
                    if distance((column, row), HOOP) >= THREE_POINT:
                        self.text(surface, "3", (
                            spot((column, row))[0] + 30,
                            spot((column, row))[1] - 30), 15, color)

    def ball(self, surface, game) -> None:
        if game.state == FLIGHT and game.shot:
            part = 1 - game.timer / game.shot.seconds
            (x, y), (hx, hy) = spot(game.shot.start), spot(HOOP)
            lift = 90 * 4 * part * (1 - part)
            self.light(surface, (round(x + (hx - x) * part), round(
                y + (hy - y) * part - lift)), "dot", YELLOW, 12)
        elif game.state == LOOSE and game.ball:
            self.light(surface, spot(game.ball), "cross", YELLOW, 16)
        elif game.state in (READY, LIVE, METER):
            x, y = spot(game.place)
            self.light(surface, (x + 22, y + 22), "dot", YELLOW, 7)
        elif game.state == SHOW:
            self.light(surface, spot(HOOP), "dot", YELLOW, 8)

    def meter(self, surface, game) -> None:
        level = game.power if game.state == METER else 0
        self.bar(surface, (1000, 200, 70, 440), level, LEVELS,
                 (right_power(game.place) - 1,), "POWER")


    # ---- the original game -----------------------------------------------
    def original(self, surface, game) -> None:
        """Twenty lights and the basket, as on the handheld."""
        def place(where):
            return 600 + (where[0] - 2) * 150, 610 - where[1] * 110

        color = WHITE if self.contrast else (170, 120, 80)
        pygame.draw.rect(surface, color, (240, 225, 720, 440), 3)
        pygame.draw.rect(surface, color, (510, 225, 180, 160), 2)
        pygame.draw.circle(surface, color, (600, 385), 90, 2)
        pygame.draw.line(surface, WHITE, (540, 160), (660, 160), 6)
        shown = game.state == classic.PAUSE and game.good
        self.light(surface, (600, 190), "dot" if shown else "ring", YELLOW,
                   20)
        for x in range(classic.COLUMNS):
            for y in range(classic.ROWS):
                self.light(surface, place((x, y)), "off")
                if (x, y) in classic.SPOTS:      # a shot can go in from here
                    left, top = place((x, y))
                    pygame.draw.line(surface, color, (left - 20, top + 36),
                                     (left + 20, top + 36), 3)
        for guard in game.defenders:
            self.light(surface, place(guard), "frame", BLUE, 20)
        self.light(surface, place(game.place),
                   "dot" if game.ball is None else "ring", RED, 22)
        if game.ball and classic.inside(game.ball):
            self.light(surface, place(game.ball), "dot", YELLOW, 12)
        self.window(surface, (300, 24), "HOME", f"{game.scores[1]:3d}", 28)
        self.window(surface, (490, 24), "QUARTER", str(game.quarter), 28)
        self.window(surface, (690, 24), "MINUTES", f"{game.minutes:2d}", 28)
        self.window(surface, (900, 24), "VISITOR", f"{game.scores[0]:3d}",
                    28)
        x = 180 if game.team == classic.HOME else 1020
        self.light(surface, (x, 72), "right" if x < 600 else "left", YELLOW,
                   16)
        self.window(surface, (140, 300), "24 SECONDS",
                    f"{int(game.shot_clock + 0.99):02d}", 34)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (112, 58, 30), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (110, 110, 804, 804), border_radius=80)
    pygame.draw.line(big, WHITE, (300, 250), (724, 250), 50)
    pygame.draw.ellipse(big, YELLOW, (340, 290, 344, 130), 40)
    pygame.draw.circle(big, RED, (512, 660), 170)


assert BOARD.collidepoint(spot((0, 0)))
