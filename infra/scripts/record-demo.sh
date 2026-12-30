#!/usr/bin/env bash
# Records the portal in a real browser and turns the video into an uncut GIF.
# docs/assets/make-demo.py cuts it into the demo of the README.
#
# It is not a verifier and nothing depends on it. It does create a real
# repository and a real workload, because a demo of a platform that fakes the
# platform is worth nothing.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${ROOT}"
[ -f .env ] && set -a && . ./.env && set +a

CONTEXT="${KUBE_CONTEXT:-kind-idp-local}"
RECORDING="${ROOT}/backstage/demo/recording"
OUT="${RECORDING}/uncut.gif"
# Playwright ships an ffmpeg, but it is a minimal build whose only video filter
# is scale - no fps, no setpts, no palettegen - so it cannot produce a decent
# GIF. A full ffmpeg runs in a container instead, which also means this script
# needs nothing installed beyond what the rest of the repository already needs.
FFMPEG_IMAGE="${FFMPEG_IMAGE:-jrottenberg/ffmpeg:6-alpine}"

echo "==> Making chromium runnable"
LIBS="$("${ROOT}/infra/scripts/playwright-libs.sh")"

echo "==> Recording"
rm -rf "${RECORDING}"
( cd backstage && \
  KUBE_CONTEXT="${CONTEXT}" GITHUB_OWNER="${GITHUB_OWNER:-Mampiz}" \
  LD_LIBRARY_PATH="${LIBS}:${LD_LIBRARY_PATH:-}" \
  yarn playwright test --config demo/playwright.demo.config.ts demo/demo.spec.ts )

video="$(find "${RECORDING}" -name '*.webm' | head -1)"
[ -n "${video}" ] || { echo "no video was produced" >&2; exit 1; }
echo "==> Recorded $(du -h "${video}" | cut -f1) of video"

mkdir -p "$(dirname "${OUT}")"
work="$(mktemp -d)"
trap 'rm -rf "${work}"' EXIT
cp "${video}" "${work}/in.webm"

# Barely sped up on purpose. An aggressive speed-up makes the file small and the
# demo impossible to follow, which defeats the point of having one. A generated
# palette keeps the UI legible after quantisation.
filters="setpts=${DEMO_SPEED:-0.9}*PTS,fps=${DEMO_FPS:-12},scale=${DEMO_WIDTH:-900}:-1:flags=lanczos"

echo "==> Converting with ${FFMPEG_IMAGE}"
docker run --rm -v "${work}":/w -w /w "${FFMPEG_IMAGE}" \
  -y -i in.webm -vf "${filters},palettegen=stats_mode=diff" palette.png >/dev/null 2>&1
docker run --rm -v "${work}":/w -w /w "${FFMPEG_IMAGE}" \
  -y -i in.webm -i palette.png \
  -lavfi "${filters}[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3" out.gif >/dev/null 2>&1

[ -s "${work}/out.gif" ] || { echo "the conversion produced nothing" >&2; exit 1; }
cp "${work}/out.gif" "${OUT}"

echo "==> Wrote ${OUT} ($(du -h "${OUT}" | cut -f1))"
echo "==> Next: set the times in docs/assets/make-demo.py and run it"
