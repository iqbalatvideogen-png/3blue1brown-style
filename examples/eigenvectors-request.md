# Worked example: "Explain eigenvectors 3Blue1Brown style, as a 60-second Short and a 7-minute video"

## Questions asked

1. Level? → First-year university.
2. Build path? → Manim for the long video, Canvas for the Short (no LaTeX on the user's laptop yet).
3. Picture the user already knows? → None.

## Core picture (gate 1)

Candidates: (a) arrows under a transformation, most knocked off their line, a few staying on it; (b) repeated application making every vector drift toward one direction; (c) a stretched rubber sheet with one fixed direction. Chosen: (a), because it moves and the special lines pop out without any formula.

## Colour key

| Concept | Colour |
| --- | --- |
| First basis direction / x | yellow `#F9D34A` |
| Second basis direction / y | teal `#2EC4B6` |
| Eigenvector lines | red `#FC6255` |
| Eigenvalue λ | red, same as its line |

## Lesson arc (gate 2), long version excerpt

| Step | s | Picture | Pause / prediction |
| --- | --- | --- | --- |
| Hook | 0–12 | 24 arrows around a circle; matrix M = [[3,1],[0,2]] applied; most tilt | "A few did something different. Which?" |
| Concrete | 12–55 | Follow (1,0): lands on (3,0), same line, 3× longer | Pause 2 s |
| Discovery | 55–110 | Try (1,1): lands on (4,2)… off its line. Try (1,−1): lands on (2,−2), same line, 2× | "Is there a rule?" |
| Proof move | 110–170 | Sweep an arrow round the circle; trace its image; the two crossings light up red | ghost circle kept |
| Aha | 170–200 | Write M v = λ v with v and λ in red, matching the two lines | 1.2 s gap before formula |
| Generalise | 200–260 | Rotation matrix: no red lines appear → complex eigenvalues teaser | open loop |

Checks recorded in `research/ledger.md`: M(1,0) = (3,0); M(1,−1) = (3−1, 0−2) = (2,−2) = 2·(1,−1); eigenvalues of an upper-triangular matrix are its diagonal 3 and 2. All recomputed with numpy.

## Short (Canvas, 9:16) shot list excerpt

```json
[
  {"id":"S01","beat":"B01","start":0.0,"end":3.0,"visual":"24 arrows on dark grid, title 'Which arrows refuse to turn?'","camera":"static","text_on_screen":"Which arrows refuse to turn?","sfx":["pluck@0.4"],"style_skill":"3blue1brown-style"},
  {"id":"S02","beat":"B02","start":3.0,"end":9.0,"visual":"grid transforms by M, ghost grid stays, arrows tilt","camera":"static","text_on_screen":"","sfx":["swell@3.0"],"style_skill":"3blue1brown-style"},
  {"id":"S03","beat":"B03","start":9.0,"end":12.0,"visual":"two lines glow red; others dim to 30%","camera":"zoom 1.0-1.3","text_on_screen":"","sfx":["chime@10.2"],"style_skill":"3blue1brown-style"}
]
```

The Canvas build starts from `templates/scene.html`: replace `M` with [[3,1],[0,2]], add the arrow ring, and reuse `drawGrid` and `arrow`.
