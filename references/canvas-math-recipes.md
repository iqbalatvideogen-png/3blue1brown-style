# Canvas math recipes

Small, deterministic techniques for the Canvas path. All functions take `t` (seconds) and must not use `Math.random()`.

## Coordinate system
- Keep a math→screen map: `toScreen(x, y) = [O.x + x·U, O.y − y·U]` with U pixels per unit. Choose U so the region of interest fills 60–70 % of the frame width (16:9) or width (9:16).
- Never mix screen and math coordinates in one function.

## Linear transformation of a grid
- Interpolate the matrix entries: A(u) = (1−u)·I + u·M with u = smootherstep(progress). This matches how the viewer expects lines to move (straight lines stay straight, origin fixed).
- Draw grid lines as images of the lines x = i and y = j: endpoints A·(i, ±N) and A·(±N, j).
- Thicker axes (1.8× width), even lines 1×, odd lines 0.6×.
- Ghost grid: identity grid in `#3A3A3A`, drawn first.
- For rotations use angle interpolation instead (interpolating rotation matrices entry-wise shrinks vectors mid-way).

## Function graph and tangent
- Sample the curve every 2–4 px in screen x; draw as one path, 5 px, round joins.
- Tangent at x0: slope from an analytic derivative, not finite differences, when you display the number.
- Secant → tangent: second point x0 + h(t) with h eased from 1.8 to 0.05; never exactly 0.
- Rise (teal) and run (yellow) as dashed legs.

## Area accumulation (integrals)
- Riemann rectangles: n(t) = round(2^k(t)), k eased 2 → 6. Fill with the variable colour at 30 %.
- Show the running total as a number updated from the same rectangles.

## Vectors
- Arrow: shaft to head base, triangular head 0.35× length max 26 px, half-angle 0.42 rad.
- Label at the tip, offset perpendicular to the arrow by 30–40 px.

## LaTeX-like text without LaTeX
- Italic serif for variables, upright for digits and operators. Use real Unicode: î ĵ π θ λ Σ ∫ √ · − ×.
- Build formulas from parts `[[text, colour], ...]`, measure each, centre the whole row (see `drawDet` in the template).
- Superscripts: 62 % size, raised 0.38 em. Fractions: draw numerator/denominator with a 3 px bar.
- For heavy formulas, pre-render SVG with MathJax CLI (`npx mathjax-full` tex2svg) and `drawImage` them; keep the colour per term by splitting the formula into several SVGs.

## Highlights
- Fill pulse: opacity += 0.25 · there_and_back(u) over 1.0–1.2 s.
- Circle a term: stroke an ellipse with dash offset animated from full length to 0 over 0.6 s.
- Indicate: scale 1 → 1.2 → 1 with there_and_back over 0.5 s, colour to accent and back.

## Thinking pause
- Keep 1–2 subtle motions (a slow pulsing point, a breathing highlight at 0.25 Hz). Never freeze completely.

## Rearrangement proofs (cut and re-lay pieces)
- Give every piece a pose `{x, y, angle}` in both layouts and interpolate: position with `lerp`, angle with the shortest turn (`angLerp`, wrap the difference into −π…π). Stagger pieces by 0.1–0.2 s so the eye can follow one.
- Keep a ghost of the original shape (`#3A3A3A` outline) while pieces travel.
- Example (circle area, see `examples/demo/demo.html`): slice k of n has apex at the circle centre and bisector angle (k + ½)·2π/n; in the strip, even slices point down with apex on the top edge at x = left + (k/2 + ½)·s, odd slices point up with apex on the bottom edge, s = 2πr/n. Width = πr + s/2, height = r.
- Show the error honestly: fill the bumps (crust beyond the chord, height r(1 − cos(π/n))) in red, then increase n (8 → 32 → 128) with a crossfade, and say "as the slices get thinner" on screen.

## Bending a curve straight (unrolling)
- Preserve arc length L and interpolate curvature κ from 1/ρ to 0, anchored at one point with a horizontal tangent: x = a.x + sin(κs)/κ, y = a.y − (1 − cos(κs))/κ for s ∈ [−L/2, L/2] (use the straight line when κ < 1e-5).
- Rings of radius ρ unrolled this way and stacked by ρ form a triangle of base 2πr and height r.

## Braces and dimension labels
- A brace is two quadratic curves meeting at a tip that points to the label; label offset = 2× brace depth + 0.7× font size along the normal. Colour the brace and label with the variable's colour.
- Pick the label side explicitly (outside the shape); never let a dimension label sit inside the area it measures.

## Camera and panels
- Camera moves (slow zoom into a detail) apply to the picture only. Draw the formula panel and prose in screen space (`panel(fn)` in the template resets the transform), or they slide out of the safe area during the zoom.
