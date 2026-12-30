#!/usr/bin/env python3
"""Cuts the recording of the portal into the demo of the README.

The recording is real and too fast to follow. This removes the pages that were
still loading, holds each step long enough to read it, and adds a caption.
No picture is altered, apart from a box around the row that changes.

    make record-demo                      # writes the uncut recording
    python3 docs/assets/make-demo.py UNCUT.gif docs/assets/demo.gif

The times below belong to the recording of 2026-08-24, which is in the history:
git show f775075:docs/assets/demo.gif > uncut.gif
"""
import subprocess
import sys

FPS = 10
BLUE = "0x1F5493"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REPLICAS = "172:299:704:31"  # the row of the page that shows them

# caption, cuts as (from, to, seconds on screen), row to mark
STEPS = [
    ("1. Pick a template: a Go service on Kubernetes", [(7.0, 7.1, 4)], None),
    ("2. Name it and choose the team that owns it",
     [(8.5, 8.6, 1.2), (9.3, 9.4, 1.8), (10.4, 10.5, 1.2), (11.05, 11.15, 2.3)], None),
    ("3. Say where the code goes", [(12.0, 12.1, 1), (13.3, 13.4, 3)], None),
    ("4. The image, port and replicas have defaults", [(15.0, 15.1, 4)], None),
    ("5. Check it and press Create", [(16.4, 16.5, 4)], None),
    ("6. It creates the repository and the service", [(17.45, 19.9, 5)], None),
    ("Done in 3 seconds, with a link to the code", [(21.0, 21.1, 5)], None),
    ("7. The service page reads the cluster: 2 pods ready", [(27.5, 27.6, 5)], REPLICAS),
    ("8. Ask for 4 with kubectl and the page follows", [(32.0, 32.1, 5.5)], REPLICAS),
]


def main(source: str, output: str) -> None:
    filters, labels = [], []
    for caption, cuts, row in STEPS:
        text = caption.replace(":", "\\:")
        for start, end, hold in cuts:
            label = f"[v{len(labels)}]"
            mark = f"drawbox={row}:color={BLUE}:t=3," if row else ""
            filters.append(
                f"[0:v]trim={start}:{end},setpts=(PTS-STARTPTS)*{hold / (end - start):.4f},"
                f"fps={FPS},tpad=stop_mode=clone:stop_duration={hold},trim=0:{hold},"
                f"setpts=PTS-STARTPTS,{mark}pad=iw:ih+54:0:54:color={BLUE},"
                f"drawtext=fontfile={FONT}:text='{text}':x=24:y=17:fontsize=21:fontcolor=white,"
                f"setsar=1{label}")
            labels.append(label)
    filters.append(
        f"{''.join(labels)}concat=n={len(labels)}:v=1,split[a][b];"
        "[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=none:diff_mode=rectangle[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", source, "-filter_complex",
                    ";".join(filters), "-map", "[out]", output], check=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
