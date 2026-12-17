# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Buruhcrypto777/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Buruhcrypto777/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme)

A scorched pot bottom does not have to mean the whole batch is lost. This
little project holds a three-step rescue for the clean rice sitting above
the burn: lift that top layer out without stirring the char through it,
let a slice of white bread under a lid soak up the smoky smell while the
rice rests, then fork-fluff and serve without adding any water that would
turn the grains soft and sticky.

## Run it

```bash
OUTPUT_DIR=./out python3 main.py
```

The script uses only the Python standard library. It prints the rescue
steps and writes the same text to `entry.txt` inside `OUTPUT_DIR`
(or the current directory when that variable is not set). The entry is a
single line of three numbered steps, sized to fit a strict 280-character
limit, and repeated runs always produce identical bytes.
