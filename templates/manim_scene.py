"""Manim Community template: the derivative as the slope of a zoomed-in curve.

Story (about 30 s):
  1. Concrete first: one curve, one point, a secant through two nearby points.
  2. Slide the second point toward the first; the secant settles onto the tangent.
  3. Aha: show the slope number updating live, then reveal f'(x) as "the slope here".

Render (Manim Community v0.18+):
  manim -qh templates/manim_scene.py TangentAsLimit                    # 1920x1080
  manim -qh -r 1080,1920 templates/manim_scene.py TangentAsLimit       # vertical 9:16
Setup and LaTeX install: see the manim-animation-engine skill.

Colour code (keep it identical across the whole video):
  x / input   -> YELLOW_C-ish  #F9D34A
  y / output  -> TEAL          #2EC4B6
  slope / rate -> RED accent   #FC6255
  curve       -> BLUE          #58C4DD
"""

from manim import (
    DOWN, LEFT, RIGHT, UP, UR, Axes, Create, DashedLine, Dot, FadeIn, FadeOut,
    Line, MathTex, Scene, Tex, ValueTracker, VGroup, Write, always_redraw, config, smooth,
)

X_COLOR = "#F9D34A"
Y_COLOR = "#2EC4B6"
SLOPE_COLOR = "#FC6255"
CURVE_COLOR = "#58C4DD"
BG = "#1C1C1C"

config.background_color = BG
PORTRAIT = config.pixel_height > config.pixel_width


def f(x: float) -> float:
    """Example curve. Any smooth function works; keep values on screen."""
    return 0.15 * x**3 - 0.9 * x + 1.5


def df(x: float) -> float:
    return 0.45 * x**2 - 0.9


class TangentAsLimit(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-1, 5, 1],
            x_length=6.5 if PORTRAIT else 10,
            y_length=6 if PORTRAIT else 5.5,
            axis_config={"color": "#ECECEC", "stroke_width": 2, "include_tip": False},
        )
        if PORTRAIT:
            axes.shift(DOWN * 1.5)
        else:
            axes.shift(DOWN * 0.4 + RIGHT * 1.2)
        curve = axes.plot(f, x_range=[-3.6, 3.6], color=CURVE_COLOR, stroke_width=5)
        title = Tex("How steep is the curve ", "right here", "?", font_size=48)
        title[1].set_color(X_COLOR)
        title.to_edge(UP, buff=0.6)

        x0 = 1.6
        h = ValueTracker(1.8)  # distance to the second point; shrinks toward 0

        p0 = Dot(axes.c2p(x0, f(x0)), color=X_COLOR, radius=0.09)
        p1 = always_redraw(lambda: Dot(axes.c2p(x0 + h.get_value(), f(x0 + h.get_value())),
                                       color=Y_COLOR, radius=0.08))

        def secant_line():
            hv = max(h.get_value(), 1e-3)
            slope = (f(x0 + hv) - f(x0)) / hv
            a, b = x0 - 1.8, x0 + 1.8
            return Line(axes.c2p(a, f(x0) + slope * (a - x0)), axes.c2p(b, f(x0) + slope * (b - x0)),
                        color=SLOPE_COLOR, stroke_width=4)

        secant = always_redraw(secant_line)
        rise_run = always_redraw(lambda: VGroup(
            DashedLine(axes.c2p(x0, f(x0)), axes.c2p(x0 + h.get_value(), f(x0)), color=X_COLOR),
            DashedLine(axes.c2p(x0 + h.get_value(), f(x0)),
                       axes.c2p(x0 + h.get_value(), f(x0 + h.get_value())), color=Y_COLOR),
        ))

        def slope_readout():
            hv = max(h.get_value(), 1e-3)
            val = (f(x0 + hv) - f(x0)) / hv
            tex = MathTex(r"\text{slope} \approx", f"{val:.2f}", font_size=44)
            tex[1].set_color(SLOPE_COLOR)
            tex.next_to(title, DOWN, buff=0.4) if PORTRAIT else tex.to_corner(UR, buff=0.8).shift(DOWN * 0.9)
            return tex

        readout = always_redraw(slope_readout)

        # 1. Concrete first: curve and one point. Pause to let the viewer look.
        self.play(Write(title), run_time=1.5)
        self.play(Create(axes), run_time=1.2)
        self.play(Create(curve), run_time=1.8, rate_func=smooth)
        self.play(FadeIn(p0, scale=1.5))
        self.wait(0.8)

        # 2. Secant through a second point, with rise (teal) over run (yellow).
        self.play(FadeIn(p1), Create(secant), FadeIn(rise_run), FadeIn(readout))
        self.wait(1.0)

        # 3. Slide the second point in. Slow down near the end: that is where the idea lives.
        self.play(h.animate.set_value(0.6), run_time=2.5, rate_func=smooth)
        self.play(h.animate.set_value(0.05), run_time=3.0, rate_func=smooth)
        self.wait(1.2)  # thinking pause

        # 4. Aha: name what the viewer has just seen.
        answer = MathTex(r"f'(", r"x", r")", r"=", r"\text{the slope here}", font_size=52)
        answer[1].set_color(X_COLOR)
        answer[4].set_color(SLOPE_COLOR)
        answer.to_edge(DOWN, buff=0.9 if PORTRAIT else 0.6)
        if not PORTRAIT:
            answer.to_edge(LEFT, buff=0.8).shift(UP * 0.3)
        self.play(Write(answer), run_time=1.5)
        check = MathTex(r"f'(1.6) =", f"{df(x0):.2f}", font_size=40).next_to(answer, DOWN, buff=0.3)
        check[1].set_color(SLOPE_COLOR)
        self.play(FadeIn(check, shift=UP * 0.2))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in (title, check, rise_run)], run_time=0.8)
        self.wait(0.5)
