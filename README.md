# Digital Clock

A clean digital clock in two versions: a desktop app written in Python, and a web page that also shows world times.

**[Open the live clock](https://theabhishekkk.github.io/Digital-Clock/)**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

![Digital clock showing hours, minutes, seconds, the date and five world cities](docs/images/preview.png)

## Features

| | Desktop | Web |
|---|---|---|
| 12-hour and 24-hour time | Yes | Yes |
| Light and dark themes | Yes | Yes |
| Full screen | Yes | Yes |
| Resizes with the window | Yes | Yes |
| World times | | Bengaluru, London, New York, Tokyo, Sydney |
| Remembers your settings | | Yes |

## Run the desktop version

You need Python 3.8 or later. There is nothing to install.

```bash
git clone https://github.com/theabhishekkk/Digital-Clock.git
cd Digital-Clock
python digital_clock.py
```

On Linux, tkinter may be a separate package: `sudo apt install python3-tk`.

| Key | Action |
|---|---|
| `H` | Switch between 12-hour and 24-hour time |
| `T` | Change the theme |
| `F` | Full screen on or off |
| `Esc` | Leave full screen |

## How it works

- Each update is timed to land just after the next second, so the display does not drift or skip.
- The time logic is separate from the window, so it can be tested without opening one.
- The web version is a single file, [docs/index.html](docs/index.html), with no libraries. GitHub Pages serves it.

## Test

```bash
python -m unittest discover tests
```

## Licence

[MIT](LICENSE) © Abhishek Ranjan
