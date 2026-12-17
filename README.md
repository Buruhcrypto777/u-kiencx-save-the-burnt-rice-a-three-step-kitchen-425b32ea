# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Buruhcrypto777/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Buruhcrypto777/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)

A blackened layer at the bottom of the pot rarely ruins everything
above it — unless somebody stirs. This project packages a short rescue
for the rice that never touched the scorch: move the clean top layer
into a fresh bowl while leaving the crust and a thin buffer behind,
rest a slice of white bread on the hot grains under a lid so it can
carry the smoky smell away, then lift the grains apart with a fork and
serve them without adding water.

## Why this order

Separation comes first because char mixed through good rice cannot be
unmixed. The bread step deals with odour only, so it adds no moisture
to rice that is already cooked and tender. Fork-fluffing at the end
keeps the grains separate instead of pressed together, which is the
texture the whole rescue is trying to protect.

## Running it

```bash
OUTPUT_DIR=./out python3 main.py
```

Nothing beyond the Python standard library is needed. The program
checks its own output before writing — one line, exactly three
numbered steps, no more than 280 characters — then saves that line to
`entry.txt` inside `OUTPUT_DIR` (the current folder if the variable is
unset) and prints it as well. Running it again rewrites the identical
bytes.
