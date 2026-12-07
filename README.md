# Trigonometry Lab

From the project folder, install Pygame Community Edition and start the demo.

```bash
python3 -m pip install --only-binary=:all: -r requirements.txt
python3 main.py
```

The package is called `pygame-ce` and the Python import is `pygame`.

Press **1–6** to switch between tasks. Change `ORBIT_RADIUS`, `SQUARE_SIZE` or `WAVE_DISTANCE` at the top of `main.py` to change the distances in pixels. The angles are in radians.

The screen's Y values increase downwards. I subtract the calculated Y offset so positive mathematical Y points upwards.

## 1. Circle

I use cosine for the horizontal offset and sine for the vertical offset. With radius `r`, the offsets are `r * cos(angle)` and `r * sin(angle)`. Their squares add up to `r²` because `cos²(angle) + sin²(angle) = 1`. Every point therefore stays the same distance from the center. I connect one point per degree for a full turn. The two colored segments show the two offsets.

A game could use these offsets to place enemies in a ring around the player.

## 2. Sine wave

I use the angle as the X value and its sine as the Y value. From 0 to 2π the graph goes from 0 to 1, back to 0, down to −1 and back to 0. The drawing shows two cycles.

A game could use this wave to make a pickup bob up and down.

## 3. Changing the wave

`2 * sin(x)` doubles the height of the peaks and the depth of the troughs. Adding π/2 inside the sine moves the whole wave left by a quarter cycle. Adding 1 outside the sine moves the graph up by one unit. I draw all three curves over the original so the changes are visible.

In a game, amplitude could control how far a platform travels, and phase could make two platforms reach the top at different times.

## 4. Orbiting point

I reuse the circle coordinates and calculate the angle from elapsed seconds times rotation speed. As time increases, the dot moves around the center at the configured radius.

This could make a shield orbit the player.

## 5. Rotating square

I start with four corners at plus or minus half the side length from the center. For each corner I calculate `x * cos(angle) - y * sin(angle)` and `x * sin(angle) + y * cos(angle)`. These give the rotated offsets. I then add the horizontal offset to the center X and subtract the vertical offset from the center Y. Four lines connect the corners, including the last corner back to the first.

This is how a game could draw a spinning square obstacle.

## 6. Moving and rotating square

I change the square's center X by `WAVE_DISTANCE * sin(elapsed * WAVE_SPEED)` and keep its center Y fixed. Sine keeps the movement between the left and right limits. The same corner calculation from task 5 keeps the square rotating around its moving center.

A game could use this for a hazard that spins while sweeping across a corridor.
