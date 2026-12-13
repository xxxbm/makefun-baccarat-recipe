"""Baccarat Rouge 540-inspired home recipe. Writes entry.txt."""
from pathlib import Path

TEXT = """\
An amber-saffron perfume in the spirit of Baccarat Rouge 540 (original blend)

Materials (fragrance/essential oils from any soap-making supplier, plus a
10 ml amber spray bottle, glass dish, and perfumer's alcohol or 190-proof
vodka): saffron, jasmine, amberwood/woody-amber, ambergris accord, fir
balsam, cedarwood, ambroxan, oakmoss, and a vanilla or ethyl-maltol
"sugar" note.

Blend in the dish, base to top (drops):
1. Base: ambroxan 10, cedarwood 4, fir balsam 3, oakmoss 2, sugar/vanilla 4.
2. Heart: amberwood 8, ambergris accord 6.
3. Top: saffron 5, jasmine 6.
Rest 10 minutes, then add 8 ml alcohol (about 20% strength, a wearable eau
de parfum). Macerate capped in the dark for 3 weeks, shaking every other
day; saffron and jasmine melt into the amber as it ages.

Apply one spray to the neck and one to a wrist without rubbing, then wait
ten minutes — ambroxan blooms late and fools beginners into overspraying. The scent is
airy-sweet saffron over warm amber wood and lasts all day. Store cool and
dark, patch-test first, and keep oakmoss low if your skin is sensitive.
"""


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(TEXT, encoding="utf-8")
            break
        except OSError:
            continue
    print(TEXT)


if __name__ == "__main__":
    main()
