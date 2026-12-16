# 3Blue1Brown-Style Math Visualization

> Dark-canvas math storytelling: transforming equations, geometric intuition, linear algebra, calculus, algorithms.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Explainer animation styles). Version 1.2.0.

Plans and builds dark-canvas mathematical storytelling in a 3Blue1Brown-style look: concrete examples before symbols, a dynamic visual proof, an "aha" reveal, thinking pauses, and consistent colour-coding of variables. Two build paths: Manim (Community edition, with a ready scene template) or a pure Canvas2D scene (transforming coordinate grid, function graphs, tangent lines, LaTeX-like labels) that renders in 16:9 and 9:16. Covers arithmetic, algebra, geometry, linear algebra, calculus, probability, complex numbers, Fourier series and differential equations. Use when the user says "3Blue1Brown style", "3b1b", "like Grant Sanderson", "Manim video", "visual proof", "math animation", "explain the intuition behind", "linear transformation animation" or "essence of calculus style".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/3blue1brown-style.git ~/.claude/skills/3blue1brown-style
```

Project-only install: clone into `<your-project>/.claude/skills/3blue1brown-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `3blue1brown-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the 3blue1brown-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  eigenvectors-request.md
references/
  canvas-math-recipes.md
  topic-pictures.md
templates/
  lesson-arc.md
  manim_scene.py
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of 3Blue1Brown, Reducible. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
