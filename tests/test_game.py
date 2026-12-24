"""The rules of LED Basketball, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

from engine import TICK
from game import (BOUNCE, COLUMNS, DOWN, FLIGHT, HOOP, LEFT, LEVELS, LIVE,
                  LOOSE, METER, METER_STEP, OVER, REACH, READY, RIGHT, ROWS,
                  SHOT_CLOCK, SHOW, STEP, UP, ComputerPlayer, Game, Rules,
                  distance, right_power)


def court(**rules):
    """A game that has started, with no defenders unless asked for."""
    game = Game(Rules(**{"defenders": 0, **rules}), 7)
    game.begin()
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def shoot(game, power):
    game.press_shot()
    game.update(METER_STEP * (power - 1) + TICK)
    game.release()


class Dice:
    """Always rolls the same number."""
    def __init__(self, number):
        self.number = number

    def random(self):
        return self.number

    def randrange(self, *args):
        return args[0] if len(args) > 1 else 0

    def choice(self, options):
        return options[0]


# ---- moving --------------------------------------------------------------
def test_nothing_moves_before_the_player_is_ready():
    game = Game(Rules(), 1)
    before = [d.place for d in game.defenders]
    game.hold(UP)
    game.press_shot()
    game.update(5)
    assert game.state == READY and game.clock == 90
    assert [d.place for d in game.defenders] == before


def test_steps_have_a_cooldown_and_can_be_held():
    game = court()
    game.hold(UP)
    assert game.place == (3, 1)
    game.hold(UP)
    assert game.place == (3, 1)
    game.update(STEP + TICK)
    assert game.place == (3, 2)
    game.hold(None)
    game.update(1)
    assert game.place == (3, 2)


def test_a_tap_that_comes_too_soon_is_not_lost():
    game = court()
    game.hold(UP)
    game.hold(None)
    game.update(0.05)
    game.hold(LEFT)
    game.hold(None)
    assert game.place == (3, 1)
    game.update(1)
    assert game.place == (2, 1)


@pytest.mark.parametrize("way, end", [
    (UP, (3, ROWS - 1)), (DOWN, (3, 0)), (LEFT, (0, 0)),
    (RIGHT, (COLUMNS - 1, 0))])
def test_the_court_has_edges(way, end):
    game = court()
    game.hold(way)
    game.update(3)
    assert game.place == end and "edge" in kinds(game)


def test_nobody_can_share_a_square():
    game = court(defenders=1, still=True)
    game.defenders[0].place = (3, 1)
    game.hold(UP)
    assert game.place == (3, 0) and kinds(game) == ["bump"]
    game = Game(Rules(defenders=3), 5)
    game.begin()
    dice = random.Random(1)
    for _ in range(3000):
        game.hold(dice.choice((UP, DOWN, LEFT, RIGHT, None)))
        game.update(TICK)
        places = [d.place for d in game.defenders]
        assert len(set(places)) == 3
        assert all(0 <= x < COLUMNS and 0 <= y < ROWS for x, y in places)
        if game.state == LIVE:
            assert game.place not in places


# ---- the defenders -------------------------------------------------------
def guard(steal):
    game = court(defenders=1)
    game.dice = Dice(steal)
    game.defenders[0].place = (3, 1)
    game.defenders[0].wait = TICK
    game.update(TICK)
    return game


def test_a_steal_comes_only_after_a_warning():
    game = guard(0.0)
    assert kinds(game) == ["reach"]
    game.update(REACH - 2 * TICK)
    assert game.state == LIVE
    game.update(3 * TICK)
    assert game.state == SHOW and kinds(game) == ["steal"]
    assert game.tally[0].steals == 1


def test_stepping_away_from_the_warning_saves_the_ball():
    game = guard(0.0)
    game.hold(LEFT)
    game.hold(None)
    game.update(TICK)
    assert "lost you" in kinds(game)
    game.update(REACH)
    assert game.state == LIVE


def test_a_failed_steal_leaves_the_defender_off_balance():
    game = guard(0.99)
    game.update(REACH + TICK)
    assert "slip" in kinds(game)
    game.update(0.7)
    assert game.state == LIVE and not kinds(game)


def test_harder_levels_have_quicker_defenders():
    acts = []
    for level in ("easy", "standard", "challenging"):
        game, count = Game(Rules(level), 3), []
        game.begin()
        game.defend = lambda *who, count=count: count.append(who)
        game.update(6)
        acts.append(len(count))
    assert acts[0] < acts[1] < acts[2]


def test_a_defender_sees_along_a_row_unless_another_is_in_the_way():
    game = court(defenders=2)
    near, far = game.defenders
    game.place, near.place, far.place = (0, 2), (3, 2), (6, 2)
    assert game.sees(near) and not game.sees(far)
    near.place = (3, 3)
    assert game.sees(far)
    far.place = (6, 4)
    assert not game.sees(far)


# ---- shooting ------------------------------------------------------------
def test_the_meter_climbs_and_lets_go_by_itself():
    game = court()
    game.press_shot()
    game.update(METER_STEP * 3 + TICK)
    assert game.state == METER and game.power == 4
    game.update(METER_STEP * LEVELS)
    assert game.state == FLIGHT
    assert [e for e in game.events if e[0] == "meter"][-1] == (
        "meter", LEVELS)


def test_the_right_power_grows_with_distance():
    for x in range(COLUMNS):
        for y in range(ROWS):
            assert 2 <= right_power((x, y)) <= LEVELS - 1
    assert right_power((3, 4)) < right_power((3, 2)) < right_power((3, 0))


def test_slow_headphones_are_made_up_for():
    game = court()
    game.press_shot()
    game.update(METER_STEP * 4 + TICK)
    game.release(delay=METER_STEP)
    shot = [e for e in game.events if e[0] == "shot"][0]
    assert shot[2] == 4


def test_chances_depend_on_distance_power_and_pressure():
    game = court(defenders=2, still=True)
    game.place = (3, 4)
    for defender, place in zip(game.defenders, ((0, 0), (6, 0))):
        defender.place = place
    best = right_power(game.place)
    close = game.chance(best)
    assert game.chance(best + 1) < close
    assert game.chance(best + 2) < game.chance(best + 1)
    game.defenders[0].place = (2, 4)
    guarded = game.chance(best)
    game.defenders[1].place = (4, 4)
    assert game.chance(best) < guarded < close < 1
    game.place = (3, 1)
    assert game.pressure() == 0
    assert game.chance(right_power(game.place)) < close


def test_a_good_shot_scores_two_and_the_other_team_gets_the_ball():
    game = court()
    game.place, game.dice = (3, 4), Dice(0.0)
    shoot(game, right_power(game.place))
    game.update(1)
    assert game.scores == [2, 0] and game.state == SHOW
    assert game.tally[0].made == game.tally[0].shots == 1
    game.update(2)
    assert game.team == 1 and game.state == READY
    assert game.shot_clock == SHOT_CLOCK


@pytest.mark.parametrize("place, on, points", [
    ((3, 0), True, 3), ((3, 0), False, 2), ((3, 1), True, 2),
    ((1, 2), True, 3)])
def test_three_points_only_from_far_away_and_when_allowed(place, on, points):
    game = court(three_points=on)
    game.place, game.dice = place, Dice(0.0)
    shoot(game, right_power(place))
    game.update(2)
    assert game.scores[0] == points


# ---- rebounds ------------------------------------------------------------
def miss(**rules):
    game = court(**rules)
    game.place, game.dice = (3, 4), Dice(0.999)
    shoot(game, right_power(game.place))
    while game.state == FLIGHT:
        game.update(TICK)
    assert game.state == LOOSE
    return game


def test_the_landing_place_is_on_the_court_and_repeatable():
    for error in range(-4, 6):
        spots = []
        for _ in range(2):
            game = court()
            game.place = (3, 2)
            game.shoot(max(1, min(LEVELS, right_power((3, 2)) + error)))
            spots.append(game.shot.lands)
        assert spots[0] == spots[1]
        assert 0 <= spots[0][0] < COLUMNS and 0 <= spots[0][1] < ROWS


def test_rebound_must_be_near_and_not_too_soon():
    game = miss()
    assert game.ball == (1, 4)
    game.place = (2, 4)
    game.rebound()
    assert game.state == LOOSE and "jump" in kinds(game)
    game.update(BOUNCE + TICK)
    game.place = (4, 4)
    game.rebound()
    assert game.state == LOOSE
    game.update(1)
    game.place, game.shot_clock = (2, 4), 3.0
    game.rebound()
    assert game.state == LIVE and game.place == (1, 4)
    assert game.shot_clock == SHOT_CLOCK and game.tally[0].rebounds == 1


def test_a_defender_on_the_ball_ends_the_turn():
    game = miss(defenders=1)
    game.defenders[0].place = game.ball
    game.update(BOUNCE - 2 * TICK)
    assert game.state == LOOSE
    game.update(4 * TICK)
    assert game.state == SHOW and "lost rebound" in kinds(game)


# ---- the clocks ----------------------------------------------------------
def test_the_shot_clock_ends_a_turn_and_ticks_at_the_end():
    game = court()
    game.update(SHOT_CLOCK - 0.5)
    assert [e for e in game.take_events()] == [
        ("hurry", n) for n in (5, 4, 3, 2, 1)]
    game.update(0.6)
    assert game.state == SHOW and kinds(game) == ["shot clock"]


def test_a_shot_in_the_air_beats_the_horn():
    game = court()
    game.place, game.dice, game.clock = (3, 4), Dice(0.0), 0.3
    shoot(game, 2)
    game.update(1)
    assert game.scores[0] == 2
    game.update(2)
    assert game.quarter == 2 and game.clock == 90 and game.team == 1


def test_a_miss_after_time_ends_the_quarter():
    game = court()
    game.place, game.dice, game.clock = (3, 4), Dice(0.999), 0.3
    shoot(game, 2)
    game.update(1)
    assert game.state == SHOW and "horn" in kinds(game)


def test_game_over_overtime_and_ties():
    for overtime, scores, state in ((True, [2, 2], READY),
                                    (False, [2, 2], OVER),
                                    (True, [4, 2], OVER)):
        game = court(quarters=1, overtime=overtime)
        game.scores, game.clock = scores, 0.05
        game.update(3)
        assert game.state == state
        assert game.quarter == (2 if state == READY else 1)


def test_practice_has_no_clocks():
    game = court(endless=True)
    game.update(60)
    assert game.state == LIVE and game.clock == 90


# ---- fairness and replay -------------------------------------------------
def test_both_teams_meet_the_same_defense():
    game = Game(Rules(), 11)
    seen = []
    for _ in range(2):
        game.begin()
        moves = []
        for _ in range(400):
            game.update(TICK)
            moves.append(tuple(d.place for d in game.defenders))
        seen.append(moves)
        game.finish("shot clock")
        game.update(2)
    assert seen[0] == seen[1] and game.team == 0


def play_through(seed, step):
    """A whole game by a scripted player who acts at fixed ticks."""
    game, log = Game(Rules(quarters=1), seed), []
    dice = random.Random(seed)
    for turn in range(200):
        game.begin()
        way = dice.choice((UP, UP, LEFT, RIGHT))
        game.hold(way)
        game.hold(None)
        if turn % 4 == 3:
            game.press_shot()
        for _ in range(round(0.5 / step)):
            game.update(step)
        game.release()
        game.rebound()
        log += game.take_events()
    return log, game.scores, game.place


def test_the_same_presses_give_the_same_game_at_any_frame_rate():
    assert play_through(4, 0.01) == play_through(4, 0.05) \
        == play_through(4, 0.002)
    assert play_through(4, 0.01) != play_through(5, 0.01)


@pytest.mark.parametrize("level", ["easy", "standard", "challenging"])
@pytest.mark.parametrize("defenders", [2, 3])
def test_computer_players_finish_whole_games(level, defenders):
    for seed in range(4):
        game = Game(Rules(level, defenders, three_points=True), seed)
        players = [ComputerPlayer(game, seed), ComputerPlayer(game, 50)]
        for _ in range(200_000):
            players[game.team].tick()
            game.tick()
            if game.state == OVER:
                break
        assert game.state == OVER and game.scores[0] != game.scores[1]
        assert min(game.scores) > 4
        assert distance(game.place, HOOP) >= 1


def test_the_computer_only_acts_on_its_own_turn():
    game = Game(Rules(solo=True), 2)
    game.pilot = ComputerPlayer(game, 2)
    game.update(3)
    assert game.state == READY and game.team == 0
    game.begin()
    game.finish("shot clock")
    game.update(2)
    assert game.computer_has_ball and game.state != READY
