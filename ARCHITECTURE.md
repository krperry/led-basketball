# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `classic.py` | rules of the original | `engine.py` |
| `handheld.py` | keys, words and sounds of the original | `classic.py`, `shell.py` |
| `game.py` | rules of the new game | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | the court | `game.py`, `classic.py`, `panel.py` |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `waves.py`, `panel.py` and `shell.py` are the same in LED
Basketball, LED Sub Chase, LED Tank Battle, LED Bowling and LED Auto Race.
Each game has its own copy, so each stands alone.

## Two games

While the original is played, `App.original` is a `Handheld`. Methods of `App`
marked `or_original` pass their work to it. Menus, settings, speech and sound
are shared.

In a step of the original's time, the defense moves first, then the ball, then
the clocks. Its states are `ready`, `live`, `shot`, `free`, `pause` and
`over`. The rest of this page is about the new game.

## The new game's state

    ready -> live -> meter -> flight -> show -> ready, or over
               ^                 |
               +---- loose <-----+

- `ready` waits for the player. No clock runs, so speech has time.
- `live` is dribbling. `meter` is holding a shot.
- `flight` is the ball in the air. Whether it goes in, and where a miss lands,
  are settled when it leaves the hand.
- `loose` is the race for a rebound.
- `show` is a pause of 1.2 seconds after a result.

`Rules` holds everything a kind of game may change. All times and chances are
at the top of `game.py`.

## One step of time

The order settles anything that happens at once:

1. The computer player, if it has the ball, presses its keys.
2. The player steps, or the meter climbs.
3. The defenders act, in order.
4. The ball flies, or a defender takes a loose ball.
5. The quarter's clock runs, then the shot clock.

So a score comes before the horn, and the horn before the shot clock.

## The defenders

Every beat, each defender takes one step. Its mood changes after 3 to 6 beats:

- **Chasing:** toward the player, if it sees them. It sees anyone within a few
  steps, or in a clear line along a row or column.
- **Guarding:** toward its own lane between the player and the hoop.

Beside the player it reaches instead. After half a second it takes the ball
with a chance that depends on the difficulty. If it fails, it rests for 0.9
seconds.

## Chances

The chance of a shot is three numbers multiplied: one for the distance (0.95
beside the hoop down to 0.25 at 8 steps), one for the power (1 for the right
light, 0.72 for the next, 0.35 for two away, else 0.08), and 0.68 for each
defender beside the player.

## Fair turns

The dice are made fresh for each possession from the game's seed and the
number of the possession. Home's fifth turn and Visitor's fifth turn therefore
start with the same defense.

## The computer player

`ComputerPlayer` presses the same controls as a person. It walks toward the
hoop, avoids squares beside defenders, and shoots with a small error that
depends on the difficulty. In quick turns the program runs its possession
without waiting and keeps only the result, so the clocks and chances are the
same as when it is played out.

## Presses

A tap that comes before the player can step again is kept for the next step.
Without that, a quick second tap would be lost.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
