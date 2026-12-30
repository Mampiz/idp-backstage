#!/usr/bin/env python3
"""Draws architecture-light.svg and architecture-dark.svg.

One drawing and two palettes, because GitHub shows the README in both themes.
The logos are from Simple Icons (CC0).
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
THEMES = {
    "light": dict(bg="#ffffff", ink="#1f2328", soft="#59636e", card="#ffffff", line="#d1d9e0", zone="#f6f8fa",
                  ok="#1a7f37", no="#cf222e", accent="#7b42bc", warm="#bc4c00", k8s="#326ce5", k8szone="#eef4ff"),
    "dark": dict(bg="#0d1117", ink="#f0f6fc", soft="#9198a1", card="#151b23", line="#3d444d", zone="#10151c",
                 ok="#4ac26b", no="#ff7b72", accent="#b48aef", warm="#f0a35e", k8s="#79a7ff", k8szone="#111a2b"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def draw(c):
    out = []

    def text(x, y, words, size=13, color="ink", weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{c[color]}" '
                   f'text-anchor="{anchor}">{words}</text>')

    def rect(x, y, w, h, fill="card", stroke="line", dash="", radius=10, width=1.2):
        dashes = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c[fill]}" '
                   f'stroke="{c[stroke]}" stroke-width="{width}"{dashes}/>')

    def icon(name, x, y, size, color):
        path = re.search(r'<path d="([^"]+)"', (HERE / "icons" / f"{name}.svg").read_text()).group(1)
        out.append(f'<path transform="translate({x} {y}) scale({size / 24})" fill="{c[color]}" d="{path}"/>')

    def card(x, y, w, h, title, detail, logo=None, color="ink"):
        rect(x, y, w, h)
        left = x + 14
        if logo:
            icon(logo, x + 14, y + h / 2 - 11, 22, color)
            left = x + 48
        lines = detail if isinstance(detail, list) else [detail]
        top = y + h / 2 - 8 * len(lines) + 4
        text(left, top, title, 14, weight=600)
        for i, line in enumerate(lines):
            text(left, top + 18 + 16 * i, line, 12, "soft")

    def arrow(points, color, label=None, at=None, anchor="middle", dash=""):
        path = "M" + " L".join(f"{x} {y}" for x, y in points)
        dashes = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<path d="{path}" fill="none" stroke="{c[color]}" stroke-width="2"{dashes} '
                   f'marker-end="url(#{color})"/>')
        if label:
            text(*at, label, 12, color, 600, anchor)

    card(24, 176, 150, 72, "Developer", ["fills in one form"])
    rect(222, 132, 190, 160, "zone", "accent", "", 10, 1.6)
    icon("backstage", 300, 150, 34, "accent")
    text(317, 210, "Backstage", 15, weight=700, anchor="middle")
    text(317, 234, "catalog, template,", 12, "soft", anchor="middle")
    text(317, 250, "live status of each service", 12, "soft", anchor="middle")
    arrow([(174, 212), (214, 212)], "accent")

    # GitHub
    rect(620, 24, 556, 112, "zone")
    icon("github", 640, 40, 20, "ink")
    text(670, 55, "GitHub", 14, weight=600)
    card(640, 70, 516, 52, "A new repository", "Go service, tests, container build, CI, docs and webapp.yaml")

    # Cluster
    rect(460, 168, 716, 264, "k8szone", "k8s", "", 12, 1.6)
    icon("kubernetes", 1036, 180, 22, "k8s")
    text(1068, 197, "Kubernetes", 14, "k8s", 700)
    card(480, 212, 180, 72, "scaffolder", ["Go. Every step can", "be repeated safely"])
    card(480, 340, 180, 72, "status-api", ["Go. Watches the", "cluster, never polls it"])
    card(730, 212, 160, 72, "WebApp", ["one resource", "per service"])
    card(960, 212, 196, 72, "webapp-operator", ["turns it into", "a running service"])
    card(960, 340, 196, 72, "Running service", ["Deployment, Service,", "autoscaler"])

    arrow([(412, 232), (472, 232)], "accent", "create", (437, 222))
    arrow([(560, 212), (560, 96), (632, 96)], "accent", "1", (548, 150))
    arrow([(660, 248), (722, 248)], "accent", "2", (690, 238))
    arrow([(890, 248), (952, 248)], "k8s")
    arrow([(1058, 284), (1058, 332)], "k8s")
    arrow([(960, 376), (668, 376)], "ok", "state as it changes", (814, 366), dash="5 4")
    arrow([(480, 376), (317, 376), (317, 300)], "ok", "what is running now", (388, 396), dash="5 4")

    markers = "".join(
        f'<marker id="{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0 0L10 5L0 10z" fill="{c[k]}"/></marker>' for k in ("accent", "ok", "k8s"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 456" font-family="{FONT}">'
            f'<defs>{markers}</defs><rect width="1200" height="456" fill="{c["bg"]}"/>' + "".join(out) + "</svg>\n")


for theme, colors in THEMES.items():
    (HERE / f"architecture-{theme}.svg").write_text(draw(colors))
