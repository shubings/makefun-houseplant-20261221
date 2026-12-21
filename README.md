# Buy the Plastic One — One Line From a Houseplant That Has Given Up

![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/shubings/makefun-houseplant-20261221/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/shubings/makefun-houseplant-20261221/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

A deterministic, standard-library-only Python entry that writes one
line (at most 160 characters) to `entry.txt`: a houseplant that has
stopped leaning toward the light and recommends its plastic
replacement, the only species that thrives on this neglect.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
