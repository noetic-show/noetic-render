from manim import *
import math
import random

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0b1020"

DIM = "#2a3550"
GOLD = "#ffd24a"
TEAL = "#4fd1c5"
RED = "#fc5c65"
VIOLET = "#9b7bff"
CY = -0.7


def T(s, size, color=WHITE):
    t = Text(s, font="DejaVu Sans", weight=BOLD, font_size=size, color=color)
    t.set_stroke(color="#0b1020", width=8, background=True)
    return t


def make_grid(lit_idx, lit_color=GOLD, base_color=DIM):
    dots = VGroup()
    for r in range(10):
        for c in range(10):
            d = Dot(radius=0.26, color=base_color)
            d.move_to([(c - 4.5) * 0.8, (4.5 - r) * 0.8 + CY, 0])
            dots.add(d)
    for i in lit_idx:
        dots[i].set_color(lit_color)
    return dots


class Short2(Scene):
    def until(self, t):
        d = t - self.time
        if d > 0.02:
            self.wait(d)

    def clear(self, dur=0.25):
        for m in self.mobjects:
            m.clear_updaters()
        if self.mobjects:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=dur)

    def construct(self):
        rng = random.Random(7)
        lit = rng.sample(range(100), 10)

        # ---- A: the myth (0 - 4.1)
        grid = make_grid(lit)
        lab = T("10% IN USE?", 46, GOLD).move_to([0, -5.4, 0])
        sch = T("schematic: 100 brain regions", 26, GREY_B).move_to([0, 3.7, 0])
        self.play(FadeIn(grid, lag_ratio=0.02), FadeIn(lab), run_time=1.2)
        self.play(FadeIn(sch), run_time=0.4)
        self.until(2.35)
        q = T("?", 320, WHITE).move_to(grid.get_center())
        self.play(FadeIn(q, scale=1.6), run_time=0.4)
        self.until(3.5)
        self.play(FadeOut(q), Transform(lab, T("NO.", 70, RED).move_to([0, -5.4, 0])), run_time=0.25)
        self.play(
            LaggedStart(*[d.animate.set_color(TEAL) for d in grid], lag_ratio=0.01),
            run_time=0.6,
        )
        self.until(4.2)
        self.clear(0.2)

        # ---- B: weight vs energy (4.1 - 12.9)
        self.until(4.4)
        H, base, W = 7.5, -4.9, 1.9
        xs = [-2.7, 2.7]
        outs = VGroup(*[
            Rectangle(width=W, height=H, stroke_color=GREY_B, stroke_width=3).move_to([x, base + H / 2, 0])
            for x in xs
        ])
        names = VGroup(
            T("BODY WEIGHT", 36, TEAL).move_to([xs[0], base - 0.5, 0]),
            T("ENERGY USE", 36, RED).move_to([xs[1], base - 0.5, 0]),
        )
        tr = ValueTracker(0)

        def fill(x, pct, color):
            def build():
                h = max(H * pct / 100 * tr.get_value(), 0.03)
                return Rectangle(width=W, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, base + h / 2, 0])
            return always_redraw(build)

        f1 = fill(xs[0], 2, TEAL)
        f2 = fill(xs[1], 20, RED)
        n1 = always_redraw(lambda: T("~%d%%" % round(2 * tr.get_value()), 84, TEAL).move_to([xs[0], base + H + 0.7, 0]))
        n2 = always_redraw(lambda: T("~%d%%" % round(20 * tr.get_value()), 84, RED).move_to([xs[1], base + H + 0.7, 0]))
        self.play(FadeIn(outs), FadeIn(names), run_time=0.6)
        self.add(f1, f2, n1, n2)
        self.until(4.95)
        self.play(tr.animate.set_value(1), run_time=3.4, rate_func=smooth)
        self.until(9.0)
        ten = T("10x", 64, GOLD).move_to([0, -0.5, 0])
        sub = T("more energy\nthan its\nweight share", 24, WHITE).move_to([0, -2.0, 0])
        self.play(FadeIn(ten, scale=1.5), FadeIn(sub), run_time=0.5)
        self.until(12.6)
        self.clear(0.25)

        # ---- C: evolution (12.9 - 18.0)
        self.until(12.92)
        grid = make_grid(lit)
        lab = T("COSTS 20% OF ENERGY", 38, TEAL).move_to([0, -5.4, 0])
        self.play(FadeIn(grid, lag_ratio=0.01), FadeIn(lab), run_time=0.9)
        self.until(15.9)
        self.play(Transform(lab, T("90% IDLE?", 60, RED).move_to([0, -5.4, 0])), run_time=0.3)
        self.play(*[Indicate(grid[i], color=RED, scale_factor=1.3) for i in range(100) if i not in lit][:30], run_time=0.8)
        self.until(17.0)
        cross = Cross(grid, stroke_color=RED, stroke_width=14).scale(1.05)
        self.play(Create(cross), run_time=0.5)
        self.play(Transform(lab, T("NOT PLAUSIBLE", 50, GOLD).move_to([0, -5.4, 0])), run_time=0.3)
        self.until(17.75)
        self.clear(0.25)

        # ---- D: whole brain active (18.0 - 21.7)
        self.until(18.0)
        grid = make_grid([])
        phases = [rng.random() * 6.28 for _ in range(100)]
        c0, c1, c2 = ManimColor(DIM), ManimColor(TEAL), ManimColor(VIOLET)

        def flicker(g):
            t = self.time
            for i, d in enumerate(g):
                a = (math.sin(t * 4 + phases[i]) + 1) / 2
                base_c = interpolate_color(c0, c1, a)
                d.set_color(interpolate_color(base_c, c2, 0.5 * (math.sin(t * 2.3 + phases[i] * 2) + 1) / 2))

        flicker(grid)
        grid.add_updater(flicker)
        lab = T("WHOLE BRAIN ACTIVE", 40, TEAL).move_to([0, -5.4, 0])
        self.play(FadeIn(grid), FadeIn(lab), run_time=0.5)
        self.until(20.7)
        z = T("Z z z", 90, GOLD).move_to([2.6, 3.95, 0])
        self.play(Transform(lab, T("EVEN DURING SLEEP", 40, GOLD).move_to([0, -5.4, 0])), FadeIn(z, shift=UP * 0.4), run_time=0.5)
        self.until(21.5)
        self.clear(0.25)

        # ---- E: small damage (21.7 - 28.4)
        self.until(21.72)
        grid = make_grid(range(100), TEAL)
        lab = T("DAMAGE TO ANY SMALL AREA", 34, GOLD).move_to([0, -5.4, 0])
        self.play(FadeIn(grid, lag_ratio=0.01), FadeIn(lab), run_time=0.8)
        self.until(23.2)
        cluster = [r * 10 + c for r in (4, 5, 6) for c in (5, 6, 7)]
        box = SurroundingRectangle(VGroup(*[grid[i] for i in cluster]), color=RED, buff=0.15, stroke_width=6)
        self.play(Create(box), *[grid[i].animate.set_color(RED) for i in cluster], run_time=0.5)
        self.until(24.6)
        self.play(*[grid[i].animate.set_color(DIM) for i in cluster], run_time=0.5)
        self.until(24.7)
        self.play(Transform(lab, T("= SOME LOSS", 64, RED).move_to([0, -5.4, 0])), run_time=0.4)
        self.until(27.9)
        self.clear(0.25)

        # ---- F: the verdict (28.4 - 31.9)
        self.until(28.45)
        big = T("10%", 230, WHITE).move_to([0, 0.8, 0])
        self.play(FadeIn(big, scale=0.8), run_time=0.4)
        strike = Line([-3.4, 0.8, 0], [3.4, 0.8, 0], color=RED, stroke_width=18)
        self.until(29.75)
        self.play(Create(strike), run_time=0.3)
        myth = T("MYTH", 120, RED).move_to([0, -2.4, 0])
        self.play(FadeIn(myth, scale=2.0), run_time=0.3)
        note = T("no solid scientific basis", 44, GOLD).move_to([0, -4.0, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.until(31.75)
        self.clear(0.25)

        # ---- G: outro (31.9 - 34.7)
        self.until(32.05)
        grid = make_grid(range(100), TEAL)
        grid.set_opacity(0.35)
        fol = T("FOLLOW", 120, GOLD).move_to([0, 0.5, 0])
        more = T("for more myths,\nchecked against\nthe evidence", 36, WHITE).move_to([0, -2.0, 0])
        self.play(FadeIn(grid), FadeIn(fol, scale=1.3), FadeIn(more), run_time=0.6)
        self.until(34.8)
