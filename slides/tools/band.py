"""Write the picture of the cover and session slides: a network on light grey, one path in black.

The corporate design of Hochschule Fulda puts the title in white boxes on a picture. Green appears
only in the graphic, never as a ground. Run from the repository root: python3 slides/tools/band.py
"""
import heapq
import math
import random
from pathlib import Path

W, H = 1066, 506
GREEN, INK, GREY = '#72BF44', '#000000', '#F4F1F2'
OUT = Path(__file__).resolve().parents[1] / 'assets'


def network(seed: int) -> tuple[list[tuple[float, float]], set[tuple[int, int]]]:
    rng = random.Random(seed)
    pts: list[tuple[float, float]] = []
    for _ in range(40000):
        if len(pts) == 110:
            break
        p = (rng.uniform(-20, W + 20), rng.uniform(-20, H + 20))
        if all(math.dist(p, q) > 62 for q in pts):
            pts.append(p)
    edges = set()
    for i, p in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: math.dist(p, pts[j]))[1:4]
        for j in near[: rng.choice([2, 3])]:
            edges.add((min(i, j), max(i, j)))
    return pts, edges


def path(pts, edges, src, dst, keep) -> list[int]:
    # Nodes near the border cost extra, so the path stays inside the picture where it can.
    adj: dict[int, list[int]] = {i: [] for i in range(len(pts))}
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    dist, prev, pq = {src: 0.0}, {}, [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v in adj[u]:
            c = d + math.dist(pts[u], pts[v]) + (0 if v in keep else 2000)
            if v not in dist or c < dist[v]:
                dist[v], prev[v] = c, u
                heapq.heappush(pq, (c, v))
    out = [dst]
    while out[-1] != src:
        out.append(prev[out[-1]])
    return out[::-1]


def svg(seed: int, name: str) -> None:
    pts, edges = network(seed)
    inside = [i for i, (x, y) in enumerate(pts) if 40 < x < W - 40 and 40 < y < H - 40]
    # The path runs from the lower left to the right edge, below the title boxes at the top left.
    src = min(inside, key=lambda i: pts[i][0] - 0.6 * pts[i][1])
    dst = max(inside, key=lambda i: pts[i][0] + 0.3 * pts[i][1])
    # The title boxes cover the top left: the path never enters that corner.
    title = {i for i, (x, y) in enumerate(pts) if x < 640 and y < 230}
    keep = set(inside) - title
    route = path(pts, {(i, j) for i, j in edges if i not in title and j not in title}, src, dst, keep)
    on = set(zip(route, route[1:])) | set(zip(route[1:], route))
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
             f'<rect width="{W}" height="{H}" fill="{GREY}"/>']
    for i, j in sorted(edges):
        if (i, j) in on:
            continue
        (x1, y1), (x2, y2) = pts[i], pts[j]
        lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GREEN}" stroke-width="3"/>')
    for i, (x, y) in enumerate(pts):
        if i not in route:
            lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{GREEN}"/>')
    d = ' '.join(f'{"M" if k == 0 else "L"}{pts[i][0]:.1f} {pts[i][1]:.1f}' for k, i in enumerate(route))
    lines.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    for i in route[:-1]:
        x, y = pts[i]
        lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{INK}"/>')
    x, y = pts[route[-1]]
    lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>')
    lines.append('</svg>')
    (OUT / name).write_text('\n'.join(lines) + '\n')


svg(7, 'band-cover.svg')
svg(11, 'band-session.svg')
