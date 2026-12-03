# The World Today — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/qiyuequkanhai/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/qiyuequkanhai/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up the world news of Thursday 3 December 2026, drawn entirely in code with the Python standard library. No images, no network, no randomness: the same command always produces the same 1024×1024 PNG.

## The stories on the page

1. **Russian strikes kill 25 across Ukraine; German embassy in Kyiv damaged** — Russian drone and missile attacks killed at least 25 people across Ukraine and damaged the German embassy and the National Opera House in Kyiv. Source: BBC News.
2. **Congress sends Epstein Files Transparency Act II to Trump** — The U.S. Senate unanimously passed the bill a day after the House approved it 419-4; it lets survivors, states and lawmakers sue the Justice Department over withheld Epstein records. Source: NPR / U.S. Senate.
3. **Tanker hits mine in Strait of Hormuz** — An oil tanker exploded and caught fire after hitting a sea mine while leaving the Strait of Hormuz, according to Iran's Revolutionary Guard navy. Source: Reuters.
4. **Nepal declares 3,915 flood missing dead** — Nepal declared nearly 4,000 people missing since August's floods officially dead, raising the confirmed toll to 5,366. Source: Associated Press / Nepal Disaster Authority.
5. **Huang faces Senate over chips in China** — Nvidia chief Jensen Huang faces a public Senate Banking hearing over how the company's AI chips reached China despite export controls. Source: Al Jazeera.
6. **Kim ends first state visit to China** — North Korea's Kim Jong Un ended his first state visit to China, with Beijing and Pyongyang pledging closer ties. Source: Associated Press.
7. **Houthi missile debris wounds four in Riyadh** — Debris from an intercepted Houthi missile injured four people in Riyadh; a separate drone strike in Yemen killed four children. Source: Al Jazeera.
8. **Bad Bunny tops Spotify Wrapped for a record fifth time** — Spotify named Bad Bunny its most-streamed artist of 2026, a record fifth time at No. 1. Source: Spotify / Associated Press.

## How it is built

`tools/build_image.py` draws the whole front page — masthead, headlines, body text and a skyline illustration — with a small built-in 5x7 bitmap font, and encodes the PNG by hand (zlib + struct, no Pillow, no other dependencies). `main.py` runs the builder and copies the finished `entry.png` into `$MAKEFUN_OUTPUT_DIR`.

Run it locally:

```sh
python3 main.py
```

(with `MAKEFUN_OUTPUT_DIR` set to the directory that should receive `entry.png`), or build the image directly:

```sh
python3 tools/build_image.py entry.png
```

## License

MIT — see [LICENSE](LICENSE).
