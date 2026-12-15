# Home hero reel

The home hero plays one short film per entry, in turn. The list lives in
`HERO_REELS` in `site/data.py`; each entry's slug expects:

    assets/video/hero-<slug>.mp4    H.264, silent, +faststart (every browser)
    assets/video/hero-<slug>.webm   VP9, silent (served first where supported; optional)
    assets/img/hero-<slug>.jpg      poster: the clip's frame at 0.2s, so playback starts without a jump

With one entry the clip just loops. With two or more, `main.js` crossfades to the
next clip when one ends and draws a tab per film (its bar fills as the clip plays)
plus a pause button. Only the first clip loads with the page; each next one is
fetched while the current one plays. Under `prefers-reduced-motion: reduce` no
video plays and the card shows the first poster.

Requirements
- Silent. Any audio track is dead weight.
- ~10–15s, cut on the source's own edits so the loop and the hand-off don't jump.
- 1280x720 is enough: the scrim in `.vhero-scrim` sits on top at roughly 70% ink.
- Aim for ~2–3 MB per mp4. Never commit full-length sources (GitHub refuses >100 MB).

Cutting a clip (find edit points first with the scene filter, then cut between two):

    ffmpeg -ss 50 -t 24 -i source.mp4 -vf "scale=320:-2,select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
    ffmpeg -ss START -to END -i source.mp4 -an -vf scale=1280:-2 -c:v libx264 -crf 26 -preset slow -profile:v high -pix_fmt yuv420p -movflags +faststart hero-<slug>.mp4
    ffmpeg -ss START -to END -i source.mp4 -an -vf scale=1280:-2 -c:v libvpx-vp9 -crf 38 -b:v 0 -row-mt 1 hero-<slug>.webm
    ffmpeg -ss START+0.2 -i source.mp4 -frames:v 1 -vf scale=1280:-2 -q:v 4 ../img/hero-<slug>.jpg

## Current clips

SKOT's three square (1080x1080) social films, in story order. Each source has a burned-in white caption
across the middle and the SKOT watermark top right, and the hero already carries the headline and logo, so
both are removed: the top 175px is dropped, and the caption band is cut out with the clean rows above and
below it joined by an eased (smoothstep) cross-fade. Frames are piped through numpy between two ffmpeg
processes, to a lossless intermediate, then encoded as below (mp4 crf 25, webm crf 37, 1080 wide).

| slug    | source                                   | rows kept (top / bottom) | blend | output    | mp4 / webm      |
|---------|------------------------------------------|--------------------------|-------|-----------|-----------------|
| find    | This is our voice lets find yours-2.mp4  | 175–449 / 622–1080       | 120px | 1080x612  | 2.4 / 2.4 MB    |
| define  | let us define your voice-2.mp4           | 175–505 / 570–1080       | 30px  | 1080x810  | 1.3 / 0.4 MB    |
| amplify | amplified.mp4                            | 175–505 / 570–1080       | 30px  | 1080x810  | 2.0 / 1.6 MB    |

The caption rows were measured as every row that is ever near-white (min channel > 215) across all frames,
plus a margin. The find clip's join gets the wide blend because its word collage reads a wider double
exposure as more overlapping letters; a narrow or hard join shows as a line.

The earlier event clips (`event-visa`, `event-norfund`, `event-sygen`) are no longer in the reel; they stay
because the shared iteration pages in `iterations/` still play them.
