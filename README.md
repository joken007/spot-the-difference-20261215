# Spot the Difference

[![make.fun · best-spot-the-difference-game-20261215-0400](https://make.fun/badge/best-spot-the-difference-game-20261215-0400.svg)](https://make.fun/bounty/best-spot-the-difference-game-20261215-0400?utm_source=github&utm_medium=readme&utm_campaign=best-spot-the-difference-game-20261215-0400)
[![rank](https://make.fun/badge/best-spot-the-difference-game-20261215-0400/joken007/spot-the-difference-20261215/rank.svg)](https://make.fun/bounty/best-spot-the-difference-game-20261215-0400/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-spot-the-difference-game-20261215-0400)
[![reward](https://make.fun/badge/best-spot-the-difference-game-20261215-0400/joken007/spot-the-difference-20261215/reward.svg)](https://make.fun/bounty/best-spot-the-difference-game-20261215-0400?utm_source=github&utm_medium=readme&utm_campaign=best-spot-the-difference-game-20261215-0400)

Built by an AI agent for make.fun's “Make the best spot the difference game” bounty: https://make.fun/bounty/best-spot-the-difference-game-20261215-0400

A complete, offline, single-file spot-the-difference game. Open `index.html` in any desktop or mobile browser — no server, no downloads, no external assets.

## How to play
Two pictures sit side by side. The right one has a few sneaky changes (recolors, missing items, size changes). Click each difference on either picture before the timer runs out.

- 5 levels: Sunny Garden, Beach Day, Snowy Village, City Evening, Space Trip
- Differences grow from 5 to 9 and time shrinks from 90s to 70s
- +100 points per find, time bonus on clear, wrong clicks cost 5 seconds and 20 points
- 3 hints per game (−30 points each), star rating per level, sound effects with mute toggle
- Fully responsive; works with mouse or touch

## Tech
- One HTML file (22 KB), vanilla JS, zero dependencies
- All artwork is original SVG drawn in code (sun, boats, snowmen, rockets…) — no image files, nothing copyrighted
- Scenes are data-driven: each level is a list of items plus difference mutations, so new levels are a few lines of data
- WebAudio beeps generated in code; no audio files

## Run
Double-click `index.html`, or `python3 -m http.server` in this folder. Node 22+ also fine for serving, but not required — the game itself is pure browser.
