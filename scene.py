from manim import *


class Hello(Scene):
    def construct(self):
        title = Text("Noetic Show", font_size=64)
        sub = Text("render test", font_size=32).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(sub, shift=UP))
        circle = Circle(color=BLUE).scale(1.2)
        self.play(Transform(title, circle), FadeOut(sub))
        self.play(circle.animate.set_fill(BLUE, opacity=0.5))
        self.wait(1)
