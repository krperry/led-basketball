"""The original Basketball, checked against its manual and videos."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
from classic import (BEATS, CORNERS, DOWN, FREE, FRONT, HOME, LEFT, LIVE,
                     OVER, PAUSE, READY, SHOT, SPOTS, UP, VISITOR, ZONES,
                     Original, Rules, way)


def alone(place=(2, 0), guards=()):
    """A game in play, with defenders that stay where they are."""
    game = Original()
    game.state, game.place, game.defenders = LIVE, place, list(guards)
    game.defend = lambda: None
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_the_start():
    game = Original()
    assert game.team == VISITOR and game.place == (4, 0)
    assert set(game.defenders) == {(0, 3), (4, 3), (1, 2), (2, 2), (3, 2)}
    assert game.minutes == 12
    game.update(5)                       # nothing runs before an arrow
    assert game.state == READY and game.clock == 150
    game.move(UP)
    game.update(1)
    assert game.state == LIVE and game.shot_clock == pytest.approx(23)


def test_steps_off_the_court_or_onto_a_defender_are_cancelled():
    game = alone((2, 0), [(2, 1)])
    game.move(DOWN)
    game.move(UP)
    assert game.place == (2, 0) and kinds(game) == ["edge", "bump"]


def test_the_places_of_the_manual_are_on_lines_to_the_basket():
    assert len(SPOTS) == 11 and FRONT not in SPOTS
    for x, y in SPOTS:
        dx, dy = abs(x - 2), abs(y - 3)
        assert not dx or not dy or dx == dy


@pytest.mark.parametrize("place", [(x, y) for x in range(5)
                                   for y in range(4)])
def test_a_free_shot_goes_in_from_these_places_only(place):
    game = alone(place)
    game.shoot()
    while game.state == SHOT:
        game.update(0.01)
    assert (game.scores[VISITOR] == 2) == (place in SPOTS)
    assert game.state == (PAUSE if place in SPOTS else FREE)


def test_a_defender_in_the_way_blocks():
    for place in SPOTS:
        for guard in way(place, FRONT):
            game = alone(place, [guard])
            assert not game.is_open()
            game.shoot()
            while game.state == SHOT:
                game.update(0.01)
            assert game.state == FREE and "blocked" in kinds(game)


def test_after_a_basket_the_same_team_goes_on_with_its_24_seconds():
    game = alone((1, 3))
    game.shot_clock = 10
    game.shoot()
    game.update(2)
    assert game.state == READY and game.team == VISITOR
    assert game.place == CORNERS[VISITOR] and 9 < game.shot_clock < 10


def test_24_seconds_are_a_turnover():
    game = alone()
    game.update(24.1)
    assert ("whistle", "time") in game.events
    game.update(1.3)
    assert game.team == HOME and game.place == (0, 0)
    assert game.shot_clock == 24 and game.state == READY


def test_a_blocked_ball_falls_back_and_goes_out():
    game = alone((2, 1), [FRONT])
    game.shoot()
    game.place = (0, 0)
    game.dice.choice = lambda ways: 0    # straight down
    seen = []
    while game.state in (SHOT, FREE):
        game.update(0.01)
        if game.ball not in seen:
            seen.append(game.ball)
    assert seen == [(2, 1), (2, 2), (2, 3), (2, 0), (2, -1)]
    assert ("whistle", "out") in game.events
    game.update(1)
    assert game.team == HOME


def test_the_ball_can_be_won_back_by_stepping_to_it_or_waiting_for_it():
    for start in ((1, 0), (2, 0)):
        game = alone(start)
        game.state, game.ball, game.wait = FREE, (2, 1), 0.2
        game.dice.choice = lambda ways: 0
        if start == (1, 0):
            game.move(UP)
            game.move((1, 0))
        game.update(0.3)
        assert game.state == LIVE and game.ball is None


def test_the_ball_takes_a_third_of_a_second_for_each_light():
    game = alone((0, 3))
    game.shoot()
    game.update(0.95)
    assert game.state == SHOT
    game.update(0.1)
    assert game.scores == [2, 0]


def test_each_defender_keeps_to_its_area():
    game = Original(seed=1)
    game.move(UP)
    for _ in range(2000):
        game.shot_clock = game.clock = 20
        game.update(0.1)
        for home, place in zip(ZONES, game.defenders):
            assert place == home or place in ZONES[home]


def test_who_opens_the_quarters():
    game, opened = Original(), []
    for quarter in range(1, 5):
        assert game.quarter == quarter
        opened.append(game.team)
        game.move(UP)
        game.clock = 0.02
        game.update(2)
    assert opened == [VISITOR, HOME, VISITOR, HOME] and game.state == OVER


def test_speed_2_is_twice_as_fast():
    assert BEATS["1"] == 2 * BEATS["2"]


@pytest.mark.parametrize("speed", BEATS)
def test_whole_games_stay_sound(speed):
    for seed in range(3):
        game, dice = Original(Rules(speed), seed), random.Random(seed)
        while game.state != OVER:
            if dice.random() < 0.2:
                game.shoot()
            else:
                game.move(dice.choice((UP, UP, LEFT, (1, 0), DOWN)))
            game.update(0.25)
            everyone = [game.place, *game.defenders]
            assert len(set(everyone)) == 6
            assert all(0 <= x < 5 and 0 <= y < 4 for x, y in everyone)


def test_the_same_presses_give_the_same_game():
    ends = []
    for step in (0.01, 0.05, 0.1):
        game = Original(seed=4)
        for turn in range(200):
            game.move((UP, LEFT, UP, (1, 0), DOWN)[turn % 5])
            if game.is_open():
                game.shoot()
            for _ in range(round(0.3 / step)):
                game.update(step)
        ends.append((game.scores, game.place, game.defenders))
    assert ends[0] == ends[1] == ends[2]


# ---- the app ---------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_original("1", seed=2)
    return app


def test_the_start_is_told(app):
    assert app.spoken[-1] == ("Quarter 1. Visitor's ball. You are in the "
                              "right corner. Press an arrow to start.")
    app.key(pygame.K_DOWN)               # the arrow with the dot
    assert app.spoken[-1] == ("Visitor 0, Home 0. Quarter 1, 12 on the "
                              "clock.")
    assert app.game.state == READY


def test_asking_changes_nothing(app):
    app.key(pygame.K_UP)
    before = app.board_view()
    for key in "stcdlbg":
        app.key(ord(key))
        assert app.spoken[-1].endswith(".")
    assert app.board_view() == before


def test_a_blind_player_can_score(tmp_path):
    """Wander about, and shoot only when the two bells are heard."""
    app, scored = make_app(tmp_path), 0
    app.welcoming = False
    dice = random.Random(1)
    app.start_original("1", seed=3)
    for _ in range(500):
        app.key(dice.choice((pygame.K_UP, pygame.K_UP, pygame.K_LEFT,
                             pygame.K_RIGHT)))
        app.played.clear()
        for _ in range(30):
            app.update(0.01)
            if heard(app, "open_way"):
                app.key(pygame.K_SPACE)
                app.played.clear()
            scored += len(heard(app, "basket"))
            app.played.clear()
    assert scored >= 3


def test_the_bells_tell_the_truth(app):
    app.key(pygame.K_UP)
    for turn in range(400):
        app.played.clear()
        app.update(0.01)
        if heard(app, "open_way"):
            assert app.game.is_open()
        if turn % 20 == 0:
            app.key((pygame.K_LEFT, pygame.K_UP, pygame.K_RIGHT)[turn % 3])


def test_all_defenders_are_heard(app):
    app.key(pygame.K_UP)
    app.game.defend = lambda: None
    app.played.clear()
    run_for(app, 0.9)
    assert len(heard(app, "defender")) >= 5


def test_the_end_and_the_high_score(app):
    app.key(pygame.K_UP)
    app.game.quarter, app.game.clock, app.game.scores = 4, 0.02, [6, 8]
    run_for(app, 4)
    assert "Home wins! Visitor 6, Home 8. A new high score!" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_RETURN)
    assert app.page == "Main menu" and app.records == {"original 1": 8}


def test_other_options_give_no_high_score(app):
    app.chosen[handheld.GUARDS] = "2"
    app.start_original("1")
    assert len(app.game.defenders) == 2 and app.original.record == ""


def test_the_menu_stops_the_original(app):
    app.key(pygame.K_UP)
    app.key(pygame.K_ESCAPE)
    clock = app.game.clock
    run_for(app, 2)
    assert app.page == "Game menu" and app.game.clock == clock
    app.actions()["Start this game again"]()
    assert app.original.speed == "1" and app.game.clock == 150


def test_random_keys_never_break_it(app):
    dice = random.Random(8)
    keys = [*handheld.ARROWS, pygame.K_SPACE, *map(ord, "stcdlbgrk")]
    for turn in range(2500):
        app.key(dice.choice(keys))
        app.update(0.1)
        app.prompt(), app.what_to_do(), app.score_line()
        if turn % 25 == 0:
            app.draw()
        if app.page != "game":
            break
    app.actions()["Play the computer"]()
    assert app.original is None and app.HINT == app.NEW_HINT
