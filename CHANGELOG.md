# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.0.1, 24 December 2026

- Pressing Enter, Space, Right Arrow or Escape during the opening announcement
  now only skips it, and then the main menu speaks. Before, Enter also chose
  the first line of a menu that you had not heard.
- A shorter opening announcement

## 1.0.0, 24 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- Games against the computer, a challenge game, and two players
- Custom games with your choice of defenders, quarters and three-point shots
- Defenders that guard, chase and reach for the ball
- A shot meter, rebounds, a shot clock and overtime
- Sounds for you, each defender, the ball, the hoop and the clocks
- Speech through JAWS, NVDA, other screen readers or Windows
- Stereo, or mono with ticks to count
- Practice, sound lessons and a sound quiz
- An opening announcement and the script that makes it
- A Windows installer
- Open source under the MIT License
