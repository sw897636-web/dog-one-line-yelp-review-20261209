[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/sw897636-web/dog-one-line-yelp-review-20261209/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/sw897636-web/dog-one-line-yelp-review-20261209/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

# A Dog's One-Line Yelp Review

An entry for the [make.fun bounty](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9): a program that writes one line — a Yelp review written by a dog about the vet, in the dog's own voice, stars and all.

## The line

> Vet: 2 stars. Incredible smells, cold floor, other dogs. I would give five, but someone put a thermometer where the sun doesn't shine and everyone acted normal about it.

169 characters, one line, pure ASCII. The vet is everything a dog loves — incredible smells, a cold floor, other dogs — worth five stars, until the thermometer moment, which everyone else pretends is normal. The star rating is part of the joke: two stars given, five deserved, three docked for one indignity.

## Run

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The output is deterministic — run it twice and the two files are byte-identical. A static copy of the entry lives in `entry.txt` in this repository.

## License

MIT — see [LICENSE](LICENSE).
