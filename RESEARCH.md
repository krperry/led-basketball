# Research

The main game is Mattel Electronics Basketball, model 2437, of 1978. This says
what is known about it, how it was found, and what is a guess.

## Sources

Read on 25 December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Mattel-Basketball)
- **Video A:** [ArcadeUSA](https://www.youtube.com/watch?v=eYUKIkORpsI), with
  a still camera and both speeds. Most measurements are from here.
- **Video B:** [Vintage Gaming
  Memories](https://www.youtube.com/watch?v=_3ZbzImpjrE), used for the buzzers
- **Video C:** [Vintage
  Apparatus](https://www.youtube.com/shorts/chyIY4_p3xw)
- **MAME:** the notes and light layout of its driver for this game. The game's
  program was not read or run.

A small program read the 21 lights in video A 30 times a second, for about two
minutes of play. The sounds were measured from its sound track.

## How it plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 5 columns by 4 rows, one in the basket, 2 digits | MAME, videos |
| The player and the ball | brighter than the defenders | manual, MAME |
| Start of the defense | both front corners, and three across row 3 | videos |
| Start of the player | right rear corner for Visitor, left for Home | manual, videos |
| A tick, and a move of the defense | about 0.45 s, or 0.22 s at speed 2 | video A |
| Steps of all defenders together | 2.7 a second, or 4.0 at speed 2 | video A |
| The ball | 0.33 s for each light, at both speeds | video A |
| Places to shoot from | 11, in a picture | manual |
| Way of a shot | straight or diagonal to the front, then the basket | video A |
| 24 seconds | real ones; they stop from a basket to your next step | video A |
| Dark after a basket or a whistle | 0.8 s | video A |
| Quarter | 2 and a half minutes, shown as 12 | manual |

- While the ball is in the air, the shooter's light blinks and can still move.
- After a block the ball falls a row at a time, sometimes sideways, and goes
  out behind the rear line. The player can catch it (video A).
- There are two versions. One shows 12 at the start, the other 15 (videos,
  MAME). This game shows 12, as the manual does.

### The defense

Each defender stays near its place. In video A the corner ones were at home
about half of the time, and otherwise one or two steps away. None ever came to
row 1, or to the outer lights of row 2. About two steps in three were toward
the player. This table compares how often each light had a defender at speed
1:

| Row | Video A | This game |
|---|---|---|
| 4 | .54 .20 .14 .25 .50 | .58 .16 .19 .16 .59 |
| 3 | .16 .56 .73 .73 .20 | .19 .59 .66 .59 .18 |
| 2 | .00 .40 .48 .12 .00 | .00 .36 .38 .35 .00 |

### The sounds

| Sound | Measured |
|---|---|
| Basket | 3186 Hz for 0.2 s, then 2540 Hz for 0.6 s |
| Whistle | 2842, 3251 and 3789 Hz in quick turns, for about 0.75 s |
| Block | a short beep of 2540 Hz |
| Buzzer | 1600 and 2675 Hz together, for about 5 s at the end of the game |

## Guesses

- How the program chooses its steps. Ours was made to look like the table.
- Where a missed shot goes. The manual says that it bounces off the board. Few
  were seen, so it falls back like a blocked one.
- The manual says that a defender with the ball passes it to others before it
  goes out. In video A it only fell back, so there are no passes here.
- Whether a shot from right before the basket counts. The manual's picture
  does not mark that place, so here it bounces off.
- The length of the buzzer after a quarter

## Not in the original

- The slow speed, fewer defenders, and other lengths of quarters
- The sounds of steps, defenders and the loose ball, the bells when the way is
  clear, and all speech
- The mark on the last five of the 24 seconds
- A shorter buzzer at the end, so that you hear the result sooner

## The new game

The game under New game is not from any handheld. These are its own ideas:

- A court of 7 by 5 with the hoop past the last row
- A power meter whose right light depends on the distance
- A warning before every steal
- Defenders that change between guarding and chasing
- Rebounds you must run to and time
- Fair, repeatable defense for two players
- The colours, shapes, layout and every sound

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. Its sounds
are made again from measured notes. The videos were only used to measure.
