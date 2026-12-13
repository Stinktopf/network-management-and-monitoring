"""Data plots that carry a mathematical idea: residuals, penalties, steps, bends.

Every plot uses the numbers printed on its slide, so figure and text agree.
Corporate design: black ink, green #72bf44 only for the main mark, grey panels, Nunito Sans.
Font sizes are chosen so labels render at about 20 px or more at the size used on the slide.
"""
from pathlib import Path
from html import escape
from math import sqrt, pi, cos, sin

OUT = Path(__file__).resolve().parents[1] / 'assets/diagrams'
INK, GREY, LIGHT, PANEL, GREEN = '#000000', '#888888', '#cccccc', '#f4f1f2', '#72bf44'
FONT = 'Nunito Sans, Arial, sans-serif'
SCALE = 1.2  # labels render at about 20 px when a plot is shown 260-300 px high
AXIS = '#555555'


def thin(w):
    """One light line system: hairlines for guides, a medium line for data, one stronger line for the main mark."""
    return 1.2 if w <= 2.5 else (1.8 if w < 4 else 2.8)


def fmt(v):
    """Number label with a typographic minus."""
    s = f'{v:g}'
    return s.replace('-', '−')


class Plot:
    """Linear data-to-pixel mapping with axes, ticks and helpers for marks."""

    def __init__(self, width, height, x0, x1, y0, y1, left=90, right=30, top=30, bottom=80, equal=False):
        self.W, self.H = width, height
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.L, self.R, self.T, self.B = left, width - right, top, height - bottom
        if equal:  # one data unit has the same length on both axes, so squares stay squares
            unit = min((self.R - self.L) / (x1 - x0), (self.B - self.T) / (y1 - y0))
            self.R = self.L + unit * (x1 - x0)
            self.T = self.B - unit * (y1 - y0)
        self.parts = []

    def px(self, x):
        return self.L + (x - self.x0) / (self.x1 - self.x0) * (self.R - self.L)

    def py(self, y):
        return self.B - (y - self.y0) / (self.y1 - self.y0) * (self.B - self.T)

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=26, anchor='middle', weight=400, color=INK, data=True, italic=False, baseline=None):
        X, Y = (self.px(x), self.py(y)) if data else (x, y)
        size = round(size * SCALE)
        extra = ' font-style="italic"' if italic else ''
        if baseline: extra += f' dominant-baseline="{baseline}"'
        # Regular weight only: emphasis comes from position and the green mark, not from bold labels.
        self.add(f'<text x="{X:.1f}" y="{Y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{extra}>{escape(str(s))}</text>')

    def line(self, x, y, xx, yy, color=INK, width=2, dash=None, data=True, cap='butt'):
        X, Y, XX, YY = (self.px(x), self.py(y), self.px(xx), self.py(yy)) if data else (x, y, xx, yy)
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{XX:.1f}" y2="{YY:.1f}" stroke="{color}" stroke-width="{thin(width)}" stroke-linecap="{cap}"{d}/>')

    def arrow(self, x, y, xx, yy, color=INK, width=2, head=10, data=True, dash=None):
        head = head * .75
        X, Y, XX, YY = (self.px(x), self.py(y), self.px(xx), self.py(yy)) if data else (x, y, xx, yy)
        dx, dy = XX - X, YY - Y
        n = sqrt(dx * dx + dy * dy) or 1
        ux, uy = dx / n, dy / n
        bx, by = XX - ux * head, YY - uy * head
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{thin(width)}"{d}/>')
        self.add(f'<path d="M{XX:.1f},{YY:.1f} L{bx - uy * head * .55:.1f},{by + ux * head * .55:.1f} L{bx + uy * head * .55:.1f},{by - ux * head * .55:.1f} Z" fill="{color}"/>')

    def polyline(self, pts, color=INK, width=3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        p = ' '.join(f'{self.px(x):.1f},{self.py(y):.1f}' for x, y in pts)
        self.add(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{thin(width)}" stroke-linejoin="round"{d}/>')

    def rect(self, x, y, xx, yy, fill=PANEL, stroke='none', width=1.5, data=True):
        X, Y, XX, YY = (self.px(x), self.py(y), self.px(xx), self.py(yy)) if data else (x, y, xx, yy)
        self.add(f'<rect x="{min(X, XX):.1f}" y="{min(Y, YY):.1f}" width="{abs(XX - X):.1f}" height="{abs(YY - Y):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{thin(width)}"/>')

    def dot(self, x, y, r=8, fill=INK, stroke=None):
        s = f' stroke="{stroke}" stroke-width="1.6"' if stroke else ''
        self.add(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r * .65:.1f}" fill="{fill}"{s}/>')

    def circle(self, x, y, radius, color=INK, width=2, dash=None, fill='none'):
        """A circle of a radius in data units (needs equal=True)."""
        rr = radius * (self.R - self.L) / (self.x1 - self.x0)
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{rr:.1f}" fill="{fill}" stroke="{color}" stroke-width="{thin(width)}"{d}/>')

    def axes(self, xticks, yticks, xlabel, ylabel, size=24, cross=None):
        """Axes along the bottom and left edge, or through `cross` = (x, y) for weight spaces."""
        ax, ay = (self.x0, self.y0) if cross is None else cross
        self.line(self.x0, ay, self.x1, ay, color=AXIS, width=1)
        self.line(ax, self.y0, ax, self.y1, color=AXIS, width=1)
        for t in xticks:
            X, Y = self.px(t), self.py(ay)
            self.line(X, Y, X, Y + 6, color=AXIS, width=1, data=False)
            if cross is None or t != ax:
                self.text(X, Y + 38, fmt(t), size, data=False)
        for t in yticks:
            X, Y = self.px(ax), self.py(t)
            self.line(X - 6, Y, X, Y, color=AXIS, width=1, data=False)
            if cross is None or t != ay:
                self.text(X - 14, Y + 8, fmt(t), size, anchor='end', data=False)
        if cross is None:
            self.text((self.L + self.R) / 2, self.B + 86, xlabel, size, data=False)
            self.text(self.L - 10, self.T - 22, ylabel, size, anchor='start', data=False)
        else:
            self.text(self.R, self.py(ay) - 18, xlabel, size, anchor='end', data=False, italic=True)
            self.text(self.px(ax) + 14, self.T + 8, ylabel, size, anchor='start', data=False, italic=True)

    def save(self, name, desc):
        body = ''.join(self.parts)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}" height="{self.H}" viewBox="0 0 {self.W} {self.H}" '
               f'role="img" aria-label="{escape(desc, quote=True)}"><title>{escape(desc)}</title>'
               f'<g font-family="{FONT}">{body}</g></svg>')
        (OUT / name).write_text(svg)


# The three synthetic load pairs of workshop 4: load now -> load one second later (Mbit/s).
PAIRS = [(20, 25), (30, 30), (40, 41)]


def load_axes(p, xlabel='Load now (Mbit/s)', ylabel='One second later (Mbit/s)', size=28):
    p.axes([20, 30, 40], [25, 30, 35, 40], xlabel, ylabel, size=size)


def load_plot(width=600):
    """The shared axes of the four forecasting-model slides: same pairs, same scale, so the four models can be compared."""
    return Plot(width, 450, 15, 45, 22, 44, left=78, right=16, top=56, bottom=98)


def regression():
    """Least squares: one line through the pairs; the thin verticals are the errors it minimizes."""
    p = load_plot()
    load_axes(p)
    b0, b1 = 8, 0.8
    p.line(16, b0 + b1 * 16, 44, b0 + b1 * 44, color=GREEN, width=5)
    for x, y in PAIRS:
        p.line(x, b0 + b1 * x, x, y, color=GREY, width=2)
        p.dot(x, y, 9)
    p.text(16.5, 38.5, 'ŷ = 8 + 0.8x', 27, anchor='start')
    p.save('regression-least-squares.svg', 'Three load pairs with the least-squares line 8 + 0.8x; thin vertical lines mark the errors')


def ridge():
    """Weight space: equally good weights lie on a line; the penalty picks the point nearest the origin."""
    p = Plot(520, 440, -4.7, 4.7, -4.7, 4.7, left=20, right=20, top=20, bottom=20, equal=True)
    p.L += (520 - 40 - (p.R - p.L)) / 2; p.R = p.L + (p.B - p.T)
    p.circle(0, 0, sqrt(13), color=GREY, width=2.5, dash='8 7')
    p.circle(0, 0, sqrt(.5), color=GREEN, width=5)
    p.axes([], [], 'w₁', 'w₂', size=24, cross=(0, 0))
    p.line(-3.7, 4.7, 4.7, -3.7, color=INK, width=3.5)
    p.dot(3, -2, 10)
    p.dot(.5, .5, 10, fill=GREEN)
    p.text(3.65, -1.75, '(3, −2)', 22, anchor='start')
    p.text(.95, .85, '(½, ½)', 22, anchor='start')
    p.save('ridge-weight-space.svg', 'Weight space: all weights on the line w1 + w2 = 1 fit equally well; the smallest penalty circle touches the line at one half, one half')


def boosting():
    """One boosting step: start at the mean, learn the residuals with one split, move half way."""
    p = load_plot()
    load_axes(p)
    p.line(16, 32, 44, 32, color=GREY, width=3, dash='10 8')
    p.text(16.5, 33.7, 'F₀ = 32', 27, anchor='start')
    p.line(35, 22, 35, 41.6, color=GREY, width=2.5, dash='4 6')
    p.text(34.2, 38.5, 'Split at 35', 27, anchor='end')
    p.polyline([(16, 29.75), (35, 29.75)], color=GREEN, width=6)
    p.polyline([(35, 36.5), (44, 36.5)], color=GREEN, width=6)
    p.text(44, 38.0, 'F₁', 27, anchor='end')
    for x, y in PAIRS:
        if abs(y - 32) > .6: p.arrow(x, 32, x, y, color=INK, width=2.5, head=11)
        p.dot(x, y, 9)
    p.save('boosting-step.svg', 'One boosting step: start at the mean 32, one split at 35 Mbit/s, half of the mean residual added on each side')


def relu():
    """A ReLU unit: flat up to the threshold, then a straight line. The bend is the learned feature."""
    p = load_plot()
    load_axes(p)
    p.polyline([(16, 30), (30, 30), (44, 30 + .8 * 14)], color=GREEN, width=6)
    for x, y in PAIRS:
        f = 30 + .8 * max(0, x - 30)
        p.dot(x, y, 9)
    p.dot(40, 38, 9, fill=GREEN)
    p.text(41, 35.3, '38', 27, anchor='start')
    p.text(30, 28.6, 'Bend at 30', 27, baseline='hanging')
    p.text(17, 31.4, 'Slope 0', 27, anchor='start')
    p.text(35.5, 38.0, 'Slope 0.8', 27, anchor='end')
    p.save('relu-bend.svg', 'A ReLU unit stays flat at 30 Mbit/s up to a load of 30 Mbit/s and rises with slope 0.8 after the bend')


def gradient_descent():
    """Cost of the slope weight for the three pairs (intercept fixed at 8): steps walk downhill and shrink."""
    xs = [x for x, _ in PAIRS]; rs = [y - 8 for _, y in PAIRS]
    cost = lambda w: sum((r - w * x) ** 2 for x, r in zip(xs, rs))
    grad = lambda w: -2 * sum(x * (r - w * x) for x, r in zip(xs, rs))
    p = Plot(600, 450, -0.05, 1.25, 0, 2000, left=92, right=20, top=56, bottom=98)
    p.axes([0, 0.4, 0.8, 1.2], [0, 1000], 'Weight w', 'Cost C', size=26)
    p.polyline([(w / 100, cost(w / 100)) for w in range(0, 126)], color=INK, width=2)
    w, eta, pts = 0.0, 0.0001, []
    for _ in range(4):
        pts.append(w); w = w - eta * grad(w)
    p.polyline([(w / 100, cost(w / 100)) for w in range(0, 81)], color=GREEN, width=5)
    for a in pts: p.dot(a, cost(a), 9)
    p.dot(0.8, cost(0.8), 9, fill=GREEN)
    p.text(0.07, cost(0) + 20, 'Start', 26, anchor='start')
    p.save('gradient-descent.svg', 'Cost of the weight w: a parabola with its minimum at 0.8; steps from 0 to 0.46, 0.66 and 0.74 get shorter as the curve flattens')


def network():
    """A small feed-forward network: three readings, two hidden neurons, one forecast."""
    p = Plot(640, 450, 0, 1, 0, 1)
    ins = [(270, 120, 'Lagoon now'), (270, 240, 'Lagoon 1 s ago'), (270, 360, 'Pacific now')]
    hid = [(430, 180), (430, 300)]
    out = (580, 240)
    R = 26
    def edge(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; n = sqrt(dx * dx + dy * dy)
        p.line(a[0] + dx / n * R, a[1] + dy / n * R, b[0] - dx / n * R, b[1] - dy / n * R, color=GREY, width=1, data=False)
    for x, y, _ in ins:
        for h in hid: edge((x, y), h)
    for h in hid: edge(h, out)
    for x, y, lab in ins:
        p.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
        p.text(x - R - 12, y + 10, lab, 26, anchor='end', data=False)
    for x, y in hid:
        p.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
        p.add(f'<polyline points="{x-14},{y+7} {x},{y+7} {x+13},{y-10}" fill="none" stroke="{GREEN}" stroke-width="2"/>')
    p.add(f'<circle cx="{out[0]}" cy="{out[1]}" r="{R}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    p.text(out[0], out[1] + 10, 'ŷ', 26, data=False)
    for x, lab in [(270, 'Input'), (430, 'Hidden'), (580, 'Output')]:
        p.text(x, 50, lab, 24, color=GREY, data=False)
    p.save('neural-network.svg', 'A small neural network: three load readings feed two hidden neurons with an activation; both feed the forecast')


def smoothing():
    """Exponential smoothing: a small alpha damps a spike but lags behind a lasting shift."""
    ys = [30] * 8 + [45] + [30] * 9 + [40] * 14  # synthetic: spike at 8 s, lasting shift at 18 s
    p = Plot(1000, 346, -0.5, 31.5, 26, 47, left=78, right=230, top=56, bottom=98)
    p.axes([0, 10, 20, 30], [30, 35, 40, 45], 'Time (s)', 'Load (Mbit/s)', size=28)
    def level(a):
        L, out = ys[0], []
        for y in ys:
            L = L + a * (y - L); out.append(L)
        return out
    for t, y in enumerate(ys): p.dot(t, y, 6)
    p.polyline(list(enumerate(level(.5))), color=GREY, width=3.5, dash='10 7')
    p.polyline(list(enumerate(level(.2))), color=GREEN, width=5)
    x = p.R + 24
    p.add(f'<circle cx="{x + 18}" cy="{p.py(44)}" r="6" fill="{INK}"/>'); p.text(x + 52, p.py(44) + 9, 'Reading', 27, anchor='start', data=False)
    p.line(x, p.py(39), x + 36, p.py(39), color=GREY, width=3.5, dash='10 7', data=False); p.text(x + 52, p.py(39) + 9, 'α = 0.5', 27, anchor='start', data=False)
    p.line(x, p.py(34), x + 36, p.py(34), color=GREEN, width=5, data=False); p.text(x + 52, p.py(34) + 9, 'α = 0.2', 27, anchor='start', data=False)
    p.text(8.7, 44.2, 'Spike', 26, anchor='start')
    p.text(31, 42.4, 'Lasting shift', 26, anchor='end')
    p.save('smoothing-alpha.svg', 'Exponential smoothing of a load series with a spike and a lasting shift for alpha 1, 0.5 and 0.2')


def origin_horizon():
    """A forecast is useful only if its horizon covers the time the action needs."""
    obs = [(-10, 30.0), (-9, 31.2), (-8, 30.6), (-7, 32.0), (-6, 32.6), (-5, 33.1), (-4, 34.2), (-3, 34.0), (-2, 35.4), (-1, 36.0), (0, 36.8)]
    p = Plot(1000, 346, -10.8, 7.8, 27, 44, left=78, right=20, top=56, bottom=98)
    p.rect(0, 27, 5, 44, fill=PANEL)
    p.text(0.3, 28.8, 'Action needs 5 s', 26, anchor='start')
    p.line(-10.8, 40, 7.8, 40, color=INK, width=2, dash='4 6')
    p.text(-10.5, 41.5, 'Warning threshold 40 Mbit/s', 26, anchor='start')
    p.axes([-10, -5, 0, 5], [30, 35, 40], 'Time relative to the origin (s)', 'Load (Mbit/s)', size=28)
    p.polyline(obs, color=INK, width=3)
    for t, y in obs: p.dot(t, y, 5)
    p.line(0, 27, 0, 44, color=INK, width=3)
    p.text(-0.3, 28.8, 'Origin', 27, anchor='end')
    p.polyline([(0, 36.8), (5, 41.0)], color=GREEN, width=3, dash='8 6')
    p.dot(1, 37.6, 9, fill='#ffffff', stroke=INK)
    p.dot(5, 41.0, 9, fill=GREEN)
    p.text(1.4, 34.6, '1 s: 37.6, too late', 26, anchor='start')
    p.text(4.5, 42.3, '5 s: 41.0', 26, anchor='end')
    p.save('origin-horizon.svg', 'Observed load up to the origin; a 1 s forecast stays below the threshold, a 5 s forecast crosses it before a 5 s routing change takes effect')


def interval_coverage():
    """Prediction band of the last-value forecast before and after the load shift (course data)."""
    import csv
    rows = list(csv.DictReader(open(OUT.parent / 'data/forecast-predictions.csv')))
    half = 2.99
    p = Plot(1000, 414, 478, 601, 14, 66, left=78, right=36, top=92, bottom=140)
    for k in range(len(rows) - 1):  # band only between consecutive observed slots
        t, t2 = int(rows[k]['time_s']), int(rows[k + 1]['time_s'])
        if t2 - t == 1:
            f, f2 = float(rows[k]['persistence']), float(rows[k + 1]['persistence'])
            pts = [(t, f - half), (t2, f2 - half), (t2, f2 + half), (t, f + half)]
            p.add('<polygon points="' + ' '.join(f'{p.px(a):.1f},{p.py(b):.1f}' for a, b in pts) + f'" fill="{PANEL}" stroke="{LIGHT}" stroke-width="0.5"/>')
    p.axes([480, 500, 520, 540, 560, 580, 600], [20, 40, 60], 'Time (s)', 'Load (Mbit/s)', size=28)
    p.line(540, 14, 540, 56, color=INK, width=2, dash='6 6')
    p.text(510, 58.5, 'Before: 51 of 55 = 93%', 26)
    p.text(600, 60.0, 'After: 44 of 55 = 80%', 26, anchor='end')
    for r in rows:
        t, a, f = int(r['time_s']), float(r['actual']), float(r['persistence'])
        miss = abs(a - f) > half
        p.dot(t, a, 6.5 if miss else 4, fill='#ffffff' if miss else INK, stroke=GREEN if miss else None)
        # Legend in the axis-title row, outside the data.
    ly = p.B + 126
    p.add(f'<rect x="{p.L}" y="{ly - 18}" width="30" height="18" fill="{PANEL}" stroke="{LIGHT}"/>')
    p.text(p.L + 40, ly, 'Band: last value ± 2.99', 25, anchor='start', data=False)
    p.add(f'<circle cx="{p.R - 300}" cy="{ly - 9}" r="4.2" fill="#ffffff" stroke="{GREEN}" stroke-width="1.6"/>')
    p.text(p.R - 286, ly, 'Outside the band', 25, anchor='start', data=False)
    p.save('interval-coverage.svg', 'Last-value prediction band of plus or minus 2.99 Mbit/s; 51 of 55 readings inside before the load shift, 44 of 55 after')


A_DELAYS, B_DELAYS = [3, 4, 3, 4, 46], [9, 10, 9, 8, 10]  # detection delays (s), workshop 3


def paired_differences():
    """Left: each outage as a pair. Right: the five differences with median and mean."""
    p = Plot(1000, 366, 0, 52, 0.4, 5.6, left=150, right=480, top=40, bottom=98)
    p.axes([0, 10, 20, 30, 40, 50], [], 'Detection delay (s)', '', size=26)
    for i, (a, b) in enumerate(zip(A_DELAYS, B_DELAYS)):
        y = 5 - i
        p.line(a, y, b, y, color=GREY, width=3)
        p.dot(b, y, 9, fill='#ffffff', stroke=INK)
        p.dot(a, y, 9)
        p.text(p.L - 16, p.py(y) + 9, f'Outage {i + 1}', 25, anchor='end', data=False)
    p.dot(18, 5.45, 8); p.text(p.px(18) + 16, p.py(5.45) + 9, 'Rule A', 25, anchor='start', data=False)
    p.dot(38, 5.45, 8, fill='#ffffff', stroke=INK); p.text(p.px(38) + 16, p.py(5.45) + 9, 'Rule B', 25, anchor='start', data=False)
    q = Plot(1000, 366, -12, 40, 0, 1, left=600, right=24, top=40, bottom=98)
    q.axes([-10, 0, 10, 20, 30, 40], [], 'A − B (s)', '', size=26)
    q.line(0, 0, 0, .8, color=LIGHT, width=2)
    for k, d in enumerate([-6, -6, -6, -4, 36]):
        q.dot(d, .32 + (.14 * k if d == -6 else 0), 9)
    q.line(-6, 0, -6, .8, color=GREEN, width=5)
    q.text(-6, .9, 'Median −6', 26, anchor='start')
    q.line(2.8, 0, 2.8, .8, color=INK, width=3, dash='8 6')
    q.text(4.4, .66, 'Mean +2.8', 26, anchor='start')
    q.text(38, .48, 'Outage 5', 25, anchor='end')
    p.parts += q.parts
    p.save('paired-differences.svg', 'Detection delays of rules A and B per outage, and the five paired differences with median minus 6 s and mean plus 2.8 s')


def t_null():
    """Null distribution of the paired t statistic (4 degrees of freedom) with the observed value."""
    from math import gamma
    nu, se, t_obs, crit = 4, 8.31, 0.34, 2.776
    dens = lambda t: gamma((nu + 1) / 2) / (sqrt(nu * pi) * gamma(nu / 2)) * (1 + t * t / nu) ** (-(nu + 1) / 2)
    p = Plot(1000, 380, -5, 5, 0, 0.42, left=40, right=40, top=40, bottom=124)
    xs = [-5 + k * .02 for k in range(501)]
    for side in (-1, 1):  # both tails beyond the observed value
        tail = [x for x in xs if side * x >= t_obs]
        pts = [(tail[0], 0)] + [(x, dens(x)) for x in tail] + [(tail[-1], 0)]
        p.add('<polygon points="' + ' '.join(f'{p.px(a):.1f},{p.py(b):.1f}' for a, b in pts) + f'" fill="{GREEN}" fill-opacity="0.45"/>')
    p.polyline([(x, dens(x)) for x in xs], color=INK, width=3)
    p.axes([-4, -2, 0, 2, 4], [], '', '', size=26)
    p.text((p.L + p.R) / 2, p.B + 116, 't = mean difference / standard error', 26, data=False)
    for t in (-4, -2, 2, 4):  # second axis: the same scale in seconds
        p.text(p.px(t), p.B + 78, f'{fmt(round(t * se))} s', 22, data=False, color=GREY)
    p.text(p.px(0), p.B + 78, '0 s', 22, data=False, color=GREY)
    p.line(t_obs, 0, t_obs, .40, color=INK, width=3)
    p.text(t_obs + .15, .395, 'Observed: t = 0.34, i.e. +2.8 s', 26, anchor='start')
    p.text(-1.25, .30, 'Green area: p ≈ 0.75', 26, anchor='end')
    p.save('p-value-null.svg', 'Null distribution of the paired t statistic with four degrees of freedom; the observed t = 0.34 leaves p of about 0.75 in both tails')


def equivalence():
    """Equivalence needs the whole interval inside the margin; our interval is far too wide."""
    p = Plot(1000, 336, -35, 35, 0, 4.8, left=30, right=30, top=30, bottom=98)
    p.rect(-5, 0, 5, 4.25, fill=PANEL)
    p.text(0, 4.45, '±5 s', 25)
    p.axes([-30, -20, -10, 0, 10, 20, 30], [], 'A − B (s)', '', size=26, cross=None)
    rows = [(3.45, -30, 30, 'Illustrative: −30 to +30', INK, 3), (2.35, -1, 1, 'Illustrative: −1 to +1, equivalent', INK, 3),
            (0.7, -20.3, 25.9, 'Our five outages: −20.3 to +25.9', GREEN, 6)]
    for y, lo, hi, label, color, w in rows:
        p.line(lo, y, hi, y, color=color, width=w, cap='round')
        p.line(lo, y - .12, lo, y + .12, color=color, width=w)
        p.line(hi, y - .12, hi, y + .12, color=color, width=w)
        p.text(hi + 1.5 if hi < 20 else lo + 1, y + .5 if hi >= 20 else y - .16, label, 25, anchor='start')
    p.dot(2.8, .7, 8, fill=GREEN)
    p.save('equivalence-intervals.svg', 'Three 95 percent intervals for A minus B against a plus or minus 5 s equivalence margin; only the interval from minus 1 to plus 1 lies inside')


def counter_reset():
    """A byte counter over time: the rate is the slope; a reset makes the naive slope negative."""
    pts = [(0, 1.0), (10, 32.25), (20, 0.02), (32, 37.52)]  # seconds after 10:00:00, MB
    p = Plot(1000, 344, -1, 35, 0, 44, left=90, right=20, top=60, bottom=98)
    p.axes([0, 10, 20, 30], [0, 10, 20, 30, 40], 'Time after 10:00:00 (s)', 'Byte counter (MB)', size=26)
    p.line(*pts[0], *pts[1], color=GREEN, width=5)
    p.line(*pts[2], *pts[3], color=GREEN, width=5)
    p.line(*pts[1], *pts[2], color=INK, width=3, dash='8 7')
    for x, y in pts: p.dot(x, y, 9)
    p.text(6.5, 8.5, '25 Mbit/s', 27, anchor='start')
    p.text(11.0, 36.0, 'Naive: −25.8 Mbit/s', 27, anchor='start')
    p.text(27.4, 13.5, '25 Mbit/s', 27, anchor='start')
    p.save('counter-reset.svg', 'Byte counter samples at 0, 10, 20 and 32 s; both green slopes are 25 Mbit/s, the naive slope across the reset is negative')


def burn_rate():
    """Budget used over time for three constant burn rates; the slope is the burn rate."""
    p = Plot(700, 450, 0, 31, 0, 108, left=84, right=20, top=56, bottom=98)
    p.axes([0, 10, 20, 30], [25, 50, 75, 100], 'Days of steady burning', 'Error budget used (%)', size=26)
    p.line(0, 100, 31, 100, color=GREY, width=2, dash='5 6')
    for burn, color, w in [(1, INK, 3), (6, INK, 3), (14.4, GREEN, 5)]:
        end = 30 / burn
        p.line(0, 0, min(end, 31), min(100, 100 * 31 / 30 * burn) if end > 31 else 100, color=color, width=w)
        p.dot(end, 100, 7, fill=color)
    p.text(18.6, 48, 'Budget empty after', 23, anchor='start')
    p.text(18.6, 35.5, 'burn 14.4: 2.1 days', 23, anchor='start')
    p.text(18.6, 23, 'burn 6: 5 days', 23, anchor='start')
    p.text(18.6, 10.5, 'burn 1: 30 days', 23, anchor='start')
    p.save('burn-rate-budget.svg', 'Error budget used over 30 days for burn rates 1, 6 and 14.4; the budget is empty after 30, 5 and about 2.1 days')


def quantiles():
    """The 100 synthetic DNS checks in rank order: median and p95 sit on the fast group, only p99 reaches the long waits."""
    p = Plot(1100, 420, 0, 101, 0, 540, left=84, right=24, top=56, bottom=98)
    p.axes([1, 50, 100], [0, 250, 500], 'Rank of the check, fastest first', 'Duration (ms)', size=24)
    for r in range(1, 101):
        p.dot(r, 20 if r <= 95 else 500, 5, fill=GREY)
    p.line(0, 44, 101, 44, color=INK, width=2, dash='6 6')
    p.text(3, 78, 'Mean 44 ms: no check lies here', 23, anchor='start')
    for r, y, label, color in [(50, 20, 'Median 20 ms', INK), (95, 20, 'p95 20 ms', INK), (99, 500, 'p99 500 ms', GREEN)]:
        p.dot(r, y, 11, fill=color)
    p.text(50, 120, 'Median 20 ms', 23)
    p.text(93, 120, 'p95 20 ms', 23, anchor='end')
    p.text(93, 500, 'p99 500 ms', 23, anchor='end', baseline='central')
    p.save('quantiles-ranked.svg', 'One hundred synthetic checks sorted by duration: 95 at 20 ms, five at 500 ms; median and p95 are 20 ms, p99 is 500 ms, the mean of 44 ms matches no check')


def step_response():
    """Synthetic load on Transit A after a controller starts moving traffic: late readings overshoot, fresh readings settle."""
    from math import exp
    p = Plot(1100, 430, 0, 180, 25, 65, left=84, right=24, top=56, bottom=98)
    p.rect(0, 38, 180, 42)
    p.axes([0, 60, 120, 180], [30, 40, 50, 60], 'Time after the first correction (s)', 'Load on Transit A (Mbit/s)', size=24)
    p.line(0, 40, 180, 40, color=GREY, width=2, dash='5 6')
    late = [(t, 40 + 20 * exp(-t / 60) * cos(2 * pi * t / 80)) for t in range(0, 181, 2)]
    fresh = [(t, 40 + 20 * exp(-t / 15)) for t in range(0, 181, 2)]
    p.polyline(fresh, color=INK, width=2, dash='6 6')
    p.polyline(late, color=GREEN, width=5)
    p.arrow(40, 40, 40, 30.6, color=INK, width=2)
    p.text(46, 31, 'Overshoot', 23, anchor='start')
    p.text(178, 60, 'Dashed: fresh readings, settled after about 35 s', 23, anchor='end')
    p.text(178, 54.5, 'Green: 30 s old readings, settled after about 140 s', 23, anchor='end')
    p.text(178, 36, 'Target 40 ± 2', 22, anchor='end')
    p.save('control-step-response.svg', 'Synthetic load on Transit A from 60 toward a target of 40 Mbit/s: acting on 30 s old readings overshoots to about 30 and settles after about 140 s, fresh readings settle after about 35 s')


def temporal_split():
    """The synthetic Lagoon series split in time: train, validate, test; a forecast at an origin may use only earlier loads."""
    import csv
    rows = list(csv.DictReader(open(OUT.parent / 'data/forecast-synthetic.csv')))
    ys = [float(r['observed_mbps']) if r['observed_mbps'] else None for r in rows]
    p = Plot(1100, 430, 0, 600, 10, 58, left=84, right=24, top=56, bottom=98)
    p.rect(0, 10, 360, 58)
    p.axes([0, 120, 240, 360, 480, 600], [20, 30, 40, 50], 'Time (s)', 'Lagoon load (Mbit/s)', size=24)
    for x in (360, 480):
        p.line(x, 10, x, 58, color=AXIS, width=1)
    p.text(180, 53, 'Training', 24)
    p.text(420, 53, 'Validation', 24)
    p.text(500, 53, 'Test', 24, anchor='start')
    seg = []
    for t, y in enumerate(ys):
        if y is None:
            if len(seg) > 1: p.polyline(seg, color=GREY, width=2)
            seg = []
        else:
            seg.append((t, y))
    if len(seg) > 1: p.polyline(seg, color=GREY, width=2)
    p.arrow(586, 50, 552, 45, color=INK, width=2)
    p.text(598, 53, 'Shift', 22, anchor='end')
    p.save('temporal-split-series.svg', 'Synthetic Lagoon load over 600 s split into training before 360 s, validation 360 to 479 s and test from 480 s, with a load shift at 540 s')


def sflow_margin():
    """Relative 95 % margin of an sFlow packet count, about 196 / sqrt(c) %, over the number of samples c on a log axis."""
    from math import log10
    p = Plot(1100, 400, 1, 5, 0, 50, left=84, right=70, top=56, bottom=98)
    p.axes([], [0, 20, 40], 'Observed samples', 'Margin (±%)', size=24)
    for e in range(1, 6):
        X, Y = p.px(e), p.py(0)
        p.line(X, Y, X, Y + 6, color=AXIS, width=1, data=False)
        p.text(X, Y + 38, f'{10 ** e:,}', 24, data=False)
    p.polyline([(e / 20, 196 / sqrt(10 ** (e / 20))) for e in range(26, 101)], color=GREY, width=3)
    for c, m in [(100, 19.6), (1000, 6.2), (10000, 2.0)]:
        p.dot(log10(c), m, 10, fill=GREEN)
        p.text(log10(c) + .06, m + 2.5, f'±{m:.1f} %', 23, anchor='start')
    p.text(5, 44, '10× more precise needs 100× the samples', 23, anchor='end')
    p.save('sflow-margin.svg', 'Approximate 95 % margin of an sFlow packet count falls with the square root of the samples: 19.6 % at 100, 6.2 % at 1,000, 2.0 % at 10,000')


def detection_budget():
    """Stages of the detection delay stacked per rule: without for: about 4 s, with for: 30s about 34 s."""
    p = Plot(1100, 320, 0, 36, 0, 2.4, left=150, right=40, top=40, bottom=96)
    p.axes([0, 4, 10, 20, 30, 34], [], 'Time until the alert fires (s)', '', size=24)
    stages = [('Probe', 2, GREY), ('Scrape', 1, LIGHT), ('Rule', 1, GREY), ('for:', 30, GREEN)]
    for y, label, parts in [(1.45, 'for: 0s', stages[:3]), (.55, 'for: 30s', stages)]:
        x = 0
        p.text(-1, y - .12, label, 24, anchor='end')
        for name, w, color in parts:
            p.rect(x, y - .3, x + w, y + .3, fill=color)
            x += w
    p.text(.4, 2.05, 'Probe 2 s, scrape 1 s, rule 1 s', 22, anchor='start')
    p.text(19, .45, 'for: 30 s', 23, color='#ffffff')
    p.save('detection-budget.svg', 'Detection delay as stacked stages: probe 2 s, scrape 1 s, rule evaluation 1 s give about 4 s, a for: duration of 30 s gives about 34 s')


def ground_truth():
    """Timeline of one injected outage: requested, first loss seen by 100 ms reference packets, alarm of rule A."""
    p = Plot(1100, 300, 11.8, 15.6, 0, 3, left=40, right=40, top=30, bottom=96)
    p.axes([12, 13, 14, 15], [], 'Experiment time (s)', '', size=24)
    for k in range(118, 157):
        t = k / 10
        p.line(t, 0, t, .25, color=GREY, width=2)
    for t, y, label, anchor in [(12.0, 2.5, 'Fault requested 12.000', 'start'), (12.05, 1.7, 'First lost packet 12.050', 'start'), (15.3, 2.5, 'Alarm 15.300', 'end')]:
        p.line(t, 0, t, y - .35, color=INK, width=2, dash='4 4')
        p.text(t, y, label, 23, anchor=anchor)
    p.arrow(12.05, .8, 15.3, .8, color=GREEN, width=4)
    p.arrow(15.3, .8, 12.05, .8, color=GREEN, width=4)
    p.text(13.7, .95, 'Measured delay 3.25 s', 23)
    p.save('ground-truth-timeline.svg', 'Timeline of one outage: fault requested at 12.000 s, first lost reference packet at 12.050 s, alarm at 15.300 s, measured delay 3.25 s, reference packets every 100 ms')


def controller_bars():
    """Demand on both transit links before and after moving 10 Mbit/s, against capacity 50."""
    p = Plot(1100, 330, 0, 4.4, 0, 70, left=84, right=24, top=50, bottom=86)
    p.axes([], [0, 25, 50], '', 'Demand (Mbit/s)', size=24)
    p.line(0, 50, 4.4, 50, color=INK, width=2, dash='6 6')
    p.text(4.4, 53, 'Capacity 50', 22, anchor='end')
    for x, v, label, color in [(.4, 60, 'A before', GREY), (1.3, 50, 'A after', GREEN), (2.5, 30, 'B before', GREY), (3.4, 40, 'B after', GREEN)]:
        p.rect(x, 0, x + .7, v, fill=color)
        p.text(x + .35, v + 2, f'{v}', 23)
        p.text(p.px(x + .35), p.B + 38, label, 23, data=False)
    p.save('controller-bars.svg', 'Demand before and after moving 10 Mbit/s: Transit A from 60 to 50, Transit B from 30 to 40, both links have capacity 50')


if __name__ == '__main__':
    regression(); ridge(); gradient_descent(); network(); boosting(); relu(); smoothing(); origin_horizon(); interval_coverage()
    paired_differences(); t_null(); equivalence(); counter_reset(); burn_rate(); quantiles(); step_response(); temporal_split(); sflow_margin()
    detection_budget(); ground_truth(); controller_bars()
