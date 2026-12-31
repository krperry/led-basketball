# LED Basketball

Mattel's little Basketball handheld of 1978, made again for blind and sighted
players. You can play it entirely by ear. It also has a picture made of
lights. Both play the same game by the same rules.

Five defenders guard the basket. You have 24 seconds. Find an opening and
shoot before it closes.

There is also a new game with a shot meter, steals and rebounds.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-basketball/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## The original game

Choose Play. It starts at speed 1. Options has speed 2, where the defense is
twice as fast, and a slow speed that is ours, for learning.

1. Visitor starts in the right rear corner, and Home in the left one. One
   person can play for both teams, or two people take turns.
2. Press an arrow to start. Each press is one step. You cannot step onto a
   defender.
3. When you hear two quick bells, nobody is in the way. Press the Space bar to
   shoot.
4. If you miss, or a defender stops the ball, it falls back toward the rear
   line. Get in its way to win it back.

The rules:

- The court has 5 columns and 4 rows. The basket is behind the middle of row
  4.
- A shot flies straight or diagonally, one light every third of a second. It
  goes in from the 11 places below, unless a defender is in its way when it
  gets there.
- Each defender keeps to its own part of the court. They never steal the ball
  and never come to row 1.
- A basket is 2 points. You start again from your corner with what is left of
  your 24 seconds, so score as often as you can.
- After 24 seconds, or when the ball goes out, the other team has it.
- There are four quarters of 2 and a half minutes. The clock counts 12
  minutes, as the manual says. Visitor opens quarters 1 and 3, and Home 2 and
  4.

The places to shoot from are marked X. Your step has a second, higher note
there.

    row 4   X X . X X
    row 3   . X X X .
    row 2   X . X . X
    row 1   . . X . .

| Key | What it does |
|---|---|
| Arrows | One step for each press |
| Space bar | Shoot |
| S | Score. Down Arrow also tells it before you start, as on the original. |
| T | Seconds left of the 24 |
| C | Quarter and game clock |
| D | Where the defenders are |
| W | Where you are, and whether the way is clear |
| B | Where the loose ball or the basket is |
| G | Everything about the game |
| Backspace, F1, Escape | As in the extended games |

## Options of the original

- **Speed:** 1; 2; slow. At first 1.
- **Defenders in the original game:** 5, 4, 3 or 2. At first 5.
- **Length of an original quarter:** 2 and a half minutes; 1 minute; 5
  minutes. At first 2 and a half minutes.

Only games with the original's options count for the high score.

[RESEARCH.md](RESEARCH.md) says how the original was measured and what is not
known.

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

1. Press the Space bar to start your turn.
2. Move with the arrow keys. Up Arrow goes toward the hoop.
3. Hold the Space bar to shoot. Let go on the note with a bell in it, or on
   the marked light.
4. If you miss, move to the bouncing ball and press R.
5. Then the other side has the ball.

## Keys of the extended games

| Key | What it does |
|---|---|
| Arrows | Move. Hold one to keep moving. |
| Space bar | Start your turn. Hold it to shoot, and let go to throw. |
| R | Jump for a rebound |
| S | Score |
| T | Seconds left to shoot |
| C | Quarter and time left |
| D | Where the defenders are |
| W | Where you are, and the right power from there |
| B | Where the hoop is, with its sound |
| G | Everything about the game |
| K | Shooting numbers |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game.

## Rules of the extended games

- The court has 7 columns and 5 rows. The hoop is just past the middle of row
  5. You start in the middle of row 1.
- Two or three defenders guard the hoop or chase you. They notice you when you
  are close or in a clear line with them.
- A defender beside you warns for half a second, then grabs for the ball. If
  you have moved away, nothing happens.
- A shot may go in or not. It depends on how far you are, how close you let go
  to the right power, and how many defenders are beside you. No shot is
  certain.
- A score is 2 points. With three-point shots on, a shot from 5 or more steps
  away is 3.
- After a miss, the ball bounces for half a second before anyone can take it.
  Press R on it or beside it. A defender takes it by standing on it. If you
  get it, you have 24 seconds again.
- You lose the ball on a steal, a lost rebound, or after 24 seconds without a
  shot.
- A game has four quarters of 90 seconds. The clocks run only during turns. A
  shot in the air when time ends still counts.
- A tied game goes to overtime, unless you choose otherwise.

## The extended games

- **Play the computer:** you are Home, against two defenders. The computer's
  own turns are played in a moment and you hear the result. Settings can have
  them played out instead.
- **Challenge the computer:** three quicker defenders, and three-point shots.
- **Two players:** two people take turns at the keyboard. Both teams' first
  turns meet the same defense, and so on, so it is fair.
- **Custom game:** choose the difficulty, players, defenders, quarters, their
  length, three-point shots, and what happens in a tie.
- **Practice:** a shot meter, an empty court, one defender standing still, and
  moving defenders. Practice has no clocks. Moving defenders use the
  difficulty in Options.

## Options of the extended games

The Custom game uses these. Moving defenders, in Practice, uses the Difficulty
too. The other games have settings of their own.

- **Difficulty:** easy; standard; challenging. At first standard.
- **Players:** one, against the computer; two, taking turns. At first one,
  against the computer.
- **Defenders:** 2 or 3. At first 2.
- **Quarters:** 1, 2 or 4. At first 4.
- **Seconds in a quarter:** 60, 90, 120 or 180. At first 90.
- **Three-point shots:** off at first
- **Tied games:** overtime; end in a tie. At first overtime.
- **Practice:** Shot meter; Empty court; One defender standing still; Moving
  defenders; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | One step for each press. |
| A | Shoot. |
| B | Where the loose ball or the basket is. |
| X | Where you are, and whether the way is clear. |
| Y | Where the defenders are. |
| Left bumper | Seconds left of the 24. |
| Right bumper | Score. Down also tells it before you start, as on the original. |
| Left trigger | Quarter and game clock. |
| Right trigger | Everything about the game. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Move. Hold one to keep moving. |
| A | Start your turn. Hold it to shoot, and let go to throw. |
| B | Jump for a rebound. |
| X | Where you are, and the right power from there. |
| Y | Where the defenders are. |
| Left bumper | Seconds left to shoot. |
| Right bumper | Score. |
| Left trigger | Quarter and time left. |
| Right trigger | Where the hoop is, with its sound. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Everything about the game; Shooting numbers. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Basketball`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- The computer's turns: quick, or played out so you can listen
- Defender sounds: from where you are, or from the middle of the court
- Sound delay: makes up for wireless headphones when you shoot
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBasketballSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `game.py`: the rules of the new game

- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Basketball is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
