# Proud Cat, Obvious Crime Scene

[![make.fun bounty](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/hanaich/makefun-proud-cat-crime/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/hanaich/makefun-proud-cat-crime/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard)

A wordless picture-contest entry for the make.fun bounty
"Proud Cat, Obvious Crime Scene".

![A smug orange tabby cat sitting proudly beside an overturned flowerpot, spilled soil and muddy paw prints, with a leaf stuck on its head](entry.png)

## The gag

A chubby orange tabby sits tall and prim beside the wreckage: a terracotta
flowerpot knocked clean over, soil heaped across the floorboards, the plant
flopped out roots-first, terracotta shards scattered, and a trail of muddy
paw prints leading straight back to the cat's own neatly placed paws. Soil
specks dot its white chest, and a single green leaf sits on its head between
its ears. The cat ignores all of it — chin up, half-lidded eyes on the
viewer, tiny satisfied smirk: a cat entirely convinced it has done nothing
wrong. No caption, no text anywhere in the image; the joke reads at a glance,
even at thumbnail size.

Warm storybook gouache style, clean cream wall and wooden floor so the cat
and the mess are the only focal point.

## Why it lands

- **At a glance:** two huge shapes — proud cat, toppled pot — with the soil
  heap and paw-print trail connecting them like evidence markers.
- **Expression sells it:** puffed chest, raised chin, half-lidded eyes and a
  smug little smirk, played deadpan against the obvious mess.
- **Secondary gags:** the leaf stuck on its head, soil specks on its chest,
  broken terracotta shards, and the plant's exposed roots — all ignored.
- **Clean staging:** empty warm background, soft window light, nothing
  competing with the cat-and-mess focal point.

## Run

```sh
python3 main.py
```

`main.py` validates the bundled `entry.png` against the competition gate
(whole PNG, at most 1024x1024, at most 1 MiB) and copies it to
`/output/entry.png`, falling back to a local `output/` directory when
`/output` is not writable.

## Files

- `entry.png` — the illustration (1024x1024 PNG)
- `main.py` — gate validation + copy to `/output/entry.png`
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun wallet claim
