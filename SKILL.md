---
name: 3blue1brown-style
description: "Plans and builds dark-canvas mathematical storytelling in a 3Blue1Brown-style look: concrete examples before symbols, a dynamic visual proof, an \"aha\" reveal, thinking pauses, and consistent colour-coding of variables. Two build paths: Manim (Community edition, with a ready scene template) or a pure Canvas2D scene (transforming coordinate grid, function graphs, tangent lines, LaTeX-like labels) that renders in 16:9 and 9:16. Covers arithmetic, algebra, geometry, linear algebra, calculus, probability, complex numbers, Fourier series and differential equations. Use when the user says \"3Blue1Brown style\", \"3b1b\", \"like Grant Sanderson\", \"Manim video\", \"visual proof\", \"math animation\", \"explain the intuition behind\", \"linear transformation animation\" or \"essence of calculus style\"."
---

# 3Blue1Brown-Style Math Visualization

Turn a mathematical idea into a short visual story where the viewer discovers the result before it is named. The skill fixes the narrative method (concrete first, guided discovery, aha, generalise), the visual grammar (dark canvas, colour-coded variables, smooth continuous transformations) and two production paths: Manim for long-form, Canvas2D for fast deterministic scenes and Shorts.

## When to use

- Any maths topic from arithmetic to differential equations where intuition matters more than procedure.
- Algorithm and CS theory visuals that are mainly geometric or algebraic (sorting is better in `visual-capitalist-data-style` or `whiteboard-sketch-style`).
- Physics or ML derivations that are really a maths idea (gradients, eigenvectors, convolution as sliding sums).

## When not to use

- Neural network architecture walk-throughs: `neural-network-explainer-style`.
- Channel strategy and topic planning for a maths channel: `math-channel-playbook`.
- Manim installation, LaTeX setup, rendering flags and voice sync: `manim-animation-engine`.
- Hand-drawn tutor look: `whiteboard-sketch-style`.

## Inputs

Read `brief.md`, `story/outline.md`, `script/script.md`, `voice/words.json` if present. Otherwise ask once:

1. The result or idea to explain, and the audience level (school, undergraduate, practitioner).
2. Build path: Manim, Canvas, or "choose for me" (default: Manim for long-form over 5 min; Canvas for Shorts and when Manim/LaTeX is not installed).
3. Aspects: 16:9, 9:16 or both.
4. The one picture the user already associates with the idea, if any.

## Workflow

1. **Find the picture.** Write the idea as one sentence, then list 3 candidate pictures that make it obvious (e.g. determinant: area of the unit square; derivative: zooming into a curve until it looks straight). Pick the one that can *move*. Write it to `story/outline.md` under `## Core picture`. **Gate:** user approves the core picture.
2. **Lesson arc.** Fill `templates/lesson-arc.md`: hook question, concrete example with real numbers, guided discovery steps, aha moment, generalisation, payoff/connection. Mark thinking pauses. **Gate:** user approves the arc (before scripting with `retention-scriptwriting`).
3. **Colour key.** Assign one colour per variable/concept and freeze it in `scenes/colour-key.md` (see style bible). Every later scene must reuse it.
4. **Representative sample (10–20 s).** Build the aha moment first, not the intro. Canvas: adapt `templates/scene.html`. Manim: adapt `templates/manim_scene.py`. Render both aspects into `review/samples/`. **Gate:** user approves the look and pacing.
5. **Scene plan.** One scene per beat in `storyboard/shots.json`. Each scene states: what moves, what stays fixed as a reference, what the viewer should predict before it happens.
6. **First full scene, then full production.** Build scene 1, get approval, then the rest. Sync animation starts to `voice/words.json` word times (±0.15 s). Hand off renders to `video-assembly-render`.

## Method: mathematical storytelling

1. **Concrete before abstract.** Start with specific numbers (a 2×2 matrix with small integers, f(x) = x² at x = 3). Symbols appear only after the viewer has seen the numbers behave.
2. **Pose a question the viewer can try.** Put it on screen, then pause 1.5–3 s with gentle ambient motion only. Say "pause and think" at most once per video.
3. **Let the picture do the proof.** The key step is a continuous transformation the viewer watches (grid shears, secant becomes tangent, rectangles rearrange). Never jump-cut across the step that carries the logic.
4. **The aha.** When the result appears, it should already be visible in the picture. Name it after the viewer sees it: highlight (fill pulse, 0.8–1.2 s), then write the formula with terms coloured to match the picture.
5. **Generalise one notch.** Change one number and replay the move fast (2–3 s) to show it was not a coincidence.
6. **Connect.** End by linking to a bigger idea or the next question; leave one open loop.
7. **Honesty.** State the conditions (e.g. "for a smooth function"). If a picture only works for a special case, say so on screen.

Topic ladder with core pictures: `references/topic-pictures.md` (arithmetic → differential equations).

## Style bible

### Canvas and colour

| Role | Hex | Rule |
| --- | --- | --- |
| Background | `#1C1C1C` | Flat, no gradient, no texture. Optional vignette ≤ 15 %. |
| Main text and axes | `#ECECEC` | Never pure white for large areas. |
| Grid / curves | `#3B82C4` lines, `#58C4DD` highlights | Grid at 85–95 % opacity, ghost grid `#3A3A3A`. |
| Variable A (x, input, first column) | `#F9D34A` yellow | Same colour in pictures and in formulas. |
| Variable B (y, output, second column) | `#2EC4B6` teal | |
| Rate / change / error | `#FC6255` red | Use sparingly; reserve for the thing changing. |
| Extra | `#83C167` green, `#9A72AC` purple | Only when more than 3 variables exist. |
| Dim | `#9A9A9A` | De-emphasised terms. |

- Colour-code once, keep forever. A variable's colour never changes across scenes.
- Fills of areas use the variable colour at 25–35 % opacity with a 3 px edge at 90 %.

### Type

- Math: Computer Modern / Latin Modern (Manim's LaTeX default). Canvas fallback: `"Latin Modern Math","CMU Serif","STIX Two Math","Linux Libertine O","Times New Roman",serif`, italic for variables, upright for numbers and operators. Latin Modern is rarely installed system-wide: run `fc-list | grep -i -E "latin modern|cmu|stix|libertine"` and look at a still before rendering.
- Prose captions: same serif, 56–64 px (16:9), 56–62 px (9:16). Labels 36–48 px.
- At most one sentence of prose on screen at a time. Formulas centred or in a fixed side panel.
- Put a background rectangle (`#1C1C1C` at 85–90 %) behind formulas that overlap the grid.

### Motion

- Rate function: smootherstep `u³(6u² − 15u + 10)` for almost everything. `there_and_back` for highlights.
- Transform durations: 1–1.5 s for small changes, 2–4 s for the key transformation. Run the key transformation once at normal speed, once slower or with a pause midway if it carries the proof.
- Lines and grids draw from the centre outward (stagger 0.03–0.05 s per line).
- Keep a ghost copy of the original (grid, curve, shape) during any transformation, so the change is measured against something.
- Camera mostly static. Allowed: slow zoom into a detail (1.0 → 1.15–4× over 2–3 s) and a matching zoom back. The zoom applies to the picture only; formulas and prose stay in a screen-space panel (template `panel()`), and text boxes are registered through `ctx.getTransform()` so readcheck sees where they really are.
- Write equations term by term on the narration words; transform equations by matching terms (Manim `TransformMatchingTex`), never by fading the whole line.

### Sound

- Quiet piano/pad bed, −24 to −28 LUFS under narration, or none.
- Soft plucks on vector appear, a gentle swell during the key transformation, one chime for the aha. Silence during thinking pauses except the bed.

### Dual aspect

- 16:9: picture centre-right, text/formula panel left (x 96–600).
- 9:16: title top band (y 140–320), formula panel under it (y 340–680), picture lower 60 %. Increase units-per-pixel so the picture fills width.

## Build paths

- **Manim.** Use `templates/manim_scene.py` (TangentAsLimit: secant to tangent with live slope readout). Requires the `manim-animation-engine` skill for install, LaTeX and render flags. Vertical render: `-r 1080,1920`; the template checks `PORTRAIT` and re-lays out.
- **Canvas.** Use `templates/scene.html` (a matrix moves the grid; unit square area becomes the determinant). Pure function of `t`, renders through `deterministic-canvas-engine`. Use when LaTeX is unavailable or for Shorts. For real LaTeX in Canvas, pre-render formulas to SVG (MathJax CLI) and draw them as images.

## Variations

1. **Classic Dark** (default): `#1C1C1C`, yellow/teal/red code, serif.
2. **Chalk Slate**: `#1F2A2A` background, chalk-white `#F2F0E6`, pastel code `#F6C85F` `#8FD6C8` `#F28B82`, slight line jitter. For softer, classroom feel.
3. **Paper Proof**: off-white `#F7F4EC` background, ink `#222222`, code `#C9822B` `#1F8A85` `#C0392B`. For print-like geometry proofs.
4. **Night Neon**: `#0D0F1A`, electric cyan `#38E1FF`, magenta `#FF4FD8`, lime `#B6FF3B`. For CS/algorithm channels.
5. **Monochrome + One**: greys only plus one accent for the single changing quantity. For minimal Shorts.

## Demo

`examples/demo/` holds a finished 44 s silent film with burned-in captions, built on the Canvas path: **why a circle's area is π r²**. Cold open (slices fan into a strip and rewind), what we know (r, 2πr), 8 slices laid head to tail with braces πr and r, a thinking pause with the bumps in red, 32 and 128 slices against a ghost of the 8-slice strip, the aha (Area = πr · r = πr² written term by term), then one notch further: rings unroll into a triangle. It shows the colour key, ghost references, the error shown honestly, and a picture-only camera push. Files: `demo.html` (scene), `cc.srt` (the narration as captions), `demo.json`, `demo-16x9.mp4`, `preview.gif`, `poster.jpg`.

Rebuild: `python3 tools/make_demo.py 3blue1brown-style --workers 2` from the library root.

## Quality checklist

- [ ] Every symbol on screen was preceded by a concrete example of it.
- [ ] The key step is shown as one continuous transformation, with a ghost reference visible.
- [ ] Colour key in `scenes/colour-key.md` is followed in every frame (spot-check 5 frames).
- [ ] At least one thinking pause (1.5–3 s) before the aha.
- [ ] All maths verified: numbers recomputed by script or by hand, conditions stated. Record checks in `research/ledger.md`.
- [ ] Formulas legible at 1080p phone view: math ≥ 40 px, no formula wider than 80 % of safe width.
- [ ] Text inside safe areas; formula panels never cover the moving part of the picture.
- [ ] Animations start within ±0.15 s of their narration words.
- [ ] Both aspects rendered and viewed.

## Common mistakes

- Starting with the definition. Start with the picture and a question.
- Too many simultaneous moving parts. One thing moves; everything else is the reference.
- Inconsistent colours (x is yellow in one scene, blue in the next).
- Rushing the aha: the formula appears in the same second as the picture. Leave 0.8–1.5 s between.
- Decorative 3D or particles that carry no meaning.
- Claiming a general result from a picture of a special case.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Manim LaTeX errors | Check `latex` and `dvisvgm` on PATH; see `manim-animation-engine`. Use the Canvas path meanwhile. |
| Grid flicker after transform | Draw lines in a fixed order; avoid sub-pixel line widths below 1.5 px. |
| Formula overlaps picture in 9:16 | Move the panel to the top band and shrink the unit length; never shrink math below 40 px. |
| Transformation reads as a jump | Lengthen to ≥ 2 s, add the ghost grid, slow the last 30 %. |
| Formula panel slides off screen during a zoom | Draw it in screen space (`panel(fn)`), not inside the camera transform. |
| Numbers on screen are wrong after a change | Compute all displayed values from the same variables used for drawing (as the template does with `M`). |

## Works with

- Receives from: `math-channel-playbook`, `video-explainer`, `story-architecture`, `retention-scriptwriting`, `storyboard-shot-planning`.
- Uses: `manim-animation-engine` (Manim path), `deterministic-canvas-engine` (Canvas path), `kinetic-typography-style` (Shorts hooks).
- Hands off to: `sound-design-mix`, `video-assembly-render`, `video-quality-review`.
- Related styles: `neural-network-explainer-style` (ML maths), `whiteboard-sketch-style`, `visual-capitalist-data-style`.

Files: `templates/scene.html`, `templates/manim_scene.py`, `templates/lesson-arc.md`, `references/topic-pictures.md`, `references/canvas-math-recipes.md`, `examples/eigenvectors-request.md`.
