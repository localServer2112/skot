# Home hero reel

The home hero plays one short clip per event, in turn. The list lives in
`HERO_REELS` in `site/data.py`; each entry's slug expects:

    assets/video/event-<slug>.mp4    H.264, silent, +faststart (every browser)
    assets/video/event-<slug>.webm   VP9, silent (served first where supported; optional)
    assets/img/event-<slug>.jpg      poster: a frame from the clip, 1280 wide

With one entry the clip just loops. With two or more, `main.js` crossfades to the
next clip when one ends and draws a tab per event (its bar fills as the clip plays)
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
    ffmpeg -ss START -to END -i source.mp4 -an -vf scale=1280:-2 -c:v libx264 -crf 26 -preset slow -profile:v high -pix_fmt yuv420p -movflags +faststart event-<slug>.mp4
    ffmpeg -ss START -to END -i source.mp4 -an -vf scale=1280:-2 -c:v libvpx-vp9 -crf 38 -b:v 0 -row-mt 1 event-<slug>.webm
    ffmpeg -ss START+0.2 -i source.mp4 -frames:v 1 -vf scale=1280:-2 -q:v 4 ../img/event-<slug>.jpg

## Current clips

- `visa`: Visa Sales Marathon, 56.5–68.46s of the event film (12s; mp4 2.3 MB, webm 1.8 MB).
- `norfund`: Norfund Event Recap, 150.80–164.28s (13.5s, kept at the source's 848x480; mp4 1.3 MB, webm 0.9 MB).
- `sygen`: SYGEN 2MINS CUT, 60.48–71.24s (10.8s; mp4 1.0 MB, webm 0.6 MB).

Sections were chosen to avoid the films' burned-in name captions and title cards.
