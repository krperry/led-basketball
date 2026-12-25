# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the original game, its rules and its keys
- `tests/test_game.py`: the rules of the new game
- `tests/test_app.py`: this game's keys, sounds and words, and a player who
  uses only the sounds
- `tests/test_shell.py`: menus, settings, speech, stopping, high scores and
  missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Steps, edges, bumps and the cooldown between steps
- Steals: the warning, slipping away, and a failed steal
- The meter, the right power, and slow headphones
- Chances by distance, power and pressure
- Two and three points, and shots at the horn
- Rebounds: where the ball lands, too soon, too far, and a defender first
- Both clocks, quarters, overtime and ties
- The same defense for both teams
- Whole games between computer players at each difficulty
- A player who drives and shoots by listening only

## Tests that need a person

None of these had been done when version 1.1.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md, never having played
- [ ] A whole game in stereo with headphones
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns or comparing scores
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Wireless headphones
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured. The mixer's buffer
  is about 6 thousandths of a second, and the sound card adds more.
- The installer is not signed.
- Linux and macOS have not been tried.
