# Omi's Puzzle Adventure

An iPhone puzzle game. Omi walks from Truro to Portscatho, clearing a puzzle type three times at each stop:

| Stop | Puzzle |
|---|---|
| Truro | Solitaire |
| Malpas | Word riddle |
| Feock | Arrows escape |
| King Harry Ferry | Water sort |
| Philleigh | Mahjong-style tiles |
| Gerrans | Shape sort |

In Portscatho, solve all six village puzzles to win the Golden Pasty.

Play: open the GitHub Pages link in Safari, then Share > Add to Home Screen. It works offline after the first load.

Everything is in `index.html`. Every puzzle generator only deals boards that can be solved. Bump `VERSION` in `sw.js` on every deploy so phones pick up the new version. `tools/make_icons.py` redraws the icons.
