"""Keys, sounds and words of LED Basketball."""
import random

import numpy as np
import pygame
import pytest
from helpers import heard, make_app, run_for

import main
import sounds
from game import (FLIGHT, LEFT, LIVE, LOOSE, METER, OVER, READY, SHOW, Rules,
                  right_power)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def test_a_turn_by_keyboard(app):
    assert "Press Space to start" in app.spoken[-1]
    press(app, pygame.K_UP)
    assert app.game.state == READY and heard(app, "not_now")
    press(app, pygame.K_SPACE)
    assert app.game.state == LIVE and heard(app, "whistle")
    app.game.defenders = []
    app.key(pygame.K_UP)
    run_for(app, 2)
    app.key_up(pygame.K_UP)
    assert app.game.place == (3, 4)
    assert [p[2] for p in heard(app, "step")] == [1, 2, 3, 4]
    app.key(pygame.K_SPACE)
    run_for(app, 0.12)
    assert app.game.state == METER
    app.key_up(pygame.K_SPACE)
    assert app.game.state == FLIGHT
    run_for(app, 1)
    assert heard(app, "let_go") and heard(app, "arc")
    assert heard(app, "swish") or heard(app, "rim")


def test_the_newest_arrow_wins_and_the_older_one_comes_back(app):
    press(app, pygame.K_SPACE)
    app.key(pygame.K_UP)
    app.key(pygame.K_LEFT)
    assert app.game.held == LEFT
    app.key_up(pygame.K_LEFT)
    assert app.game.held == (0, 1)
    app.key_up(pygame.K_UP)
    assert app.game.held is None


def test_stopping_lets_go_of_the_keys_and_the_shot(app):
    press(app, pygame.K_SPACE)
    app.key(pygame.K_LEFT)
    app.key(pygame.K_SPACE)
    assert app.game.state == METER
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.game.held is None and app.game.state == LIVE
    app.key(pygame.K_ESCAPE)
    before = app.game.place
    run_for(app, 1.4)
    assert app.game.place == before


def test_asking_never_changes_the_game(app):
    g = app.game
    press(app, pygame.K_SPACE)
    g.scores, g.place, g.clock, g.shot_clock = [12, 7], (1, 2), 61, 9.5
    g.defenders[0].place, g.defenders[1].place = (1, 4), (4, 1)
    app.show_events()
    for key, words in (
            (pygame.K_s, "Home 12, Visitor 7."),
            (pygame.K_t, "10 seconds to shoot."),
            (pygame.K_c, "Quarter 1, 1 minute 1 second left."),
            (pygame.K_d, "Defender 1: 2 up. Defender 2: 1 down, 3 right."),
            (pygame.K_l, "Column 2 of 7, row 3 of 5. Power 6."),
            (pygame.K_b, "Hoop: 3 up, 2 right."),
            (pygame.K_k, "Home: 0 of 0 shots")):
        before = (g.state, g.place, g.clock, g.ticks)
        app.key(key)
        assert app.spoken[-1].startswith(words)
        assert (g.state, g.place, g.clock, g.ticks) == before
    app.key(pygame.K_g)
    for words in ("Home 12", "1 minute", "10 seconds", "Column 2", "1 down"):
        assert words in app.spoken[-1]
    text = app.spoken[-1]
    app.key(pygame.K_BACKSPACE)
    assert app.spoken[-1] == text


# ---- sound tells what the picture tells ----------------------------------
def test_the_bell_is_on_the_marked_light(app):
    press(app, pygame.K_SPACE)
    app.game.defenders = []
    app.key(pygame.K_SPACE)
    run_for(app, 1.1)
    notes = heard(app, "meter")
    assert [n[2] for n in notes] == list(range(1, 11))
    assert [n[2] for n in notes if n[3]] == [right_power((3, 0))]


def test_every_defender_is_heard_from_where_it_is(app):
    press(app, pygame.K_SPACE)
    seen = set()
    for _ in range(300):
        app.played.clear()
        app.update(0.01)
        for _, _, number, ahead in heard(app, "defender"):
            place = app.game.defenders[number].place
            assert ahead == place[1] - app.game.place[1]
            seen.add(number)
        assert len(heard(app, "defender")) <= 1
    assert seen == {0, 1}


def test_a_closer_defender_is_heard_more_often(app):
    app.start(Rules(defenders=1, endless=True, still=True), seed=1)
    press(app, pygame.K_SPACE)
    counts = []
    for place in ((3, 4), (3, 1)):
        app.game.defenders[0].place = place
        app.played.clear()
        run_for(app, 3)
        counts.append(len(heard(app, "defender")))
    assert counts[1] > counts[0] * 1.5


def test_the_reach_warning_comes_at_once_and_has_its_own_channel(app):
    press(app, pygame.K_SPACE)
    guard = app.game.defenders[0]
    guard.place, guard.wait = (3, 1), 0.01
    app.update(0.01)
    assert heard(app, "reach") == [("warning", "reach")]
    run_for(app, 0.05)
    app.key(pygame.K_LEFT)
    assert app.channels["warning"].get_busy()


def test_the_loose_ball_can_be_found_by_ear(app):
    press(app, pygame.K_SPACE)
    app.game.defenders = []
    app.game.place, app.game.ball = (1, 0), (5, 3)
    app.game.state, app.game.timer = LOOSE, 0.1
    run_for(app, 1)
    assert heard(app, "loose")[0][2] == 3
    low, high = (pygame.sndarray.array(app.sound(
        "loose", 3, side=side, reach=6)).astype(int) for side in (-4, 4))
    assert np.abs(low[:, 0]).sum() > np.abs(low[:, 1]).sum()
    assert np.abs(high[:, 0]).sum() < np.abs(high[:, 1]).sum()


def test_every_defender_place_is_different_in_mono(app):
    app.chosen["Speakers"] = "mono"
    for number in range(3):
        made = {pygame.sndarray.array(app.sound(
            "defender", number, ahead, side=side, reach=6)).tobytes()
            for ahead in range(-4, 5) for side in (-5, -3, -1, 0, 1, 3, 5)}
        assert len(made) == 9 * 7


def play_by_ear(app):
    """Drive to the hoop and shoot on the bell, using only the sounds."""
    app.played.clear()
    press(app, pygame.K_SPACE)
    g, row, shooting, dodge = app.game, 0, False, 0
    for _ in range(3000):
        app.update(0.01)
        for _, name, *details in app.played:
            if name == "step":
                row = details[0]
            elif name == "reach" or name == "bump":
                press(app, app.rng.choice((pygame.K_LEFT, pygame.K_RIGHT)))
                dodge = 40
            elif name == "meter" and details[1]:
                app.key_up(pygame.K_SPACE)
            elif name in ("points", "lost", "horn"):
                return name
            elif name == "loose" and not g.held:
                press(app, pygame.K_r)
        app.played.clear()
        dodge -= 1
        if g.state == LIVE and not shooting and dodge < 0:
            if row >= 3:
                app.key(pygame.K_SPACE)
                shooting = True
            else:
                press(app, pygame.K_UP)
        shooting = shooting and g.state != LIVE
    raise AssertionError("the turn never ended")


def test_a_player_can_score_by_ear_alone(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    ends = []
    for seed in range(30):
        app.start(Rules(), seed=seed)
        ends.append(play_by_ear(app))
    assert ends.count("points") >= 8


def test_sounds_and_speech_never_change_the_game(tmp_path):
    """The same presses with everything on, in mono, and off."""
    logs = []
    for choices in ({}, {"Speakers": "mono", "Announcements": "short"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(quarters=1), seed=9)
        for _ in range(1500):
            key = dice.choice((pygame.K_UP, pygame.K_LEFT, pygame.K_RIGHT,
                               pygame.K_SPACE, pygame.K_r, pygame.K_d))
            app.key(key)
            run_for(app, 0.05)
            app.key_up(key)
            g = app.game
            if g is None:
                break
            log.append((g.state, g.place, tuple(g.scores), g.clock,
                        tuple(d.place for d in g.defenders)))
        logs.append(log)
    assert logs[0] == logs[1] == logs[2] and len(logs[0]) > 500


# ---- speech --------------------------------------------------------------
def test_results_are_told_with_the_next_turn(app):
    press(app, pygame.K_SPACE)
    app.game.finish("steal", 0)
    count = len(app.spoken)
    run_for(app, 0.5)
    assert len(app.spoken) == count
    run_for(app, 1.5)
    assert app.spoken[-1] == ("Defender 1 stole the ball. Visitor's ball. "
                              "Press Space to start.")


def test_nothing_is_said_by_itself_during_a_turn(app):
    press(app, pygame.K_SPACE)
    count = len(app.spoken)
    while app.game.state != SHOW:
        app.update(0.01)
        assert len(app.spoken) == count


@pytest.mark.parametrize("turns", ["quick", "played out"])
def test_the_computers_turn(app, turns):
    app.chosen["The computer's turns"] = turns
    app.start(Rules(solo=True), "You are Home. ", "standard", seed=4)
    assert "You are Home. Your ball." in app.spoken[-1]
    press(app, pygame.K_SPACE)
    app.game.finish("shot clock")
    count = len(app.spoken)
    run_for(app, 1.3)
    assert app.game.computer_has_ball
    assert turns == "played out" or len(app.spoken) == count
    app.key(pygame.K_UP)
    assert heard(app, "not_now")
    for _ in range(9000):
        app.update(0.01)
        if app.game.team == 0:
            break
    run_for(app, 0.2)
    assert app.game.team == 0 and app.game.clock < 90
    assert "Your ball. Press Space" in app.spoken[-1]
    assert "omputer" in app.spoken[-1]
    assert ("shot clock ran out" in app.spoken[-1]) == (turns == "quick")


def test_the_end_of_a_game_and_the_high_score(app):
    app.start(Rules(quarters=1, solo=True), "", "standard", seed=4)
    press(app, pygame.K_SPACE)
    app.game.scores, app.game.clock = [9, 4], 0.02
    run_for(app, 4)
    assert app.game.state == OVER
    assert "You win! Home 9, Visitor 4. A new high score!" in app.spoken[-1]
    assert app.records == {"standard": 9}
    app.draw()
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_every_kind_of_game_starts_and_draws(app):
    assert app.chosen[main.KIND] == main.ORIGINAL
    for kind in [*main.App.KINDS, *main.App.PAGES[main.DRILLS]]:
        for line in ("Play" if kind in main.App.KINDS else kind,):
            if line in app.actions():
                app.leave_game()
                if line == "Play":
                    app.chosen[main.KIND] = kind
                app.actions()[line]()
                assert app.page == "game", line
                if line == "Play":
                    assert bool(app.original) == (kind == main.ORIGINAL)
                press(app, pygame.K_SPACE)
                run_for(app, 0.5)
                app.draw()


def test_higher_notes_are_nearer_the_hoop():
    assert list(sounds.ROW_NOTES) == sorted(sounds.ROW_NOTES)
