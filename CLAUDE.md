# ToolSnack: daily Short

YouTube channel: ToolSnack, @GetToolSnack. English, for people who use AI tools at work or for study.
One video = one tool-agnostic AI trick the viewer can use today. The owner speaks Uzbek: report to him in Uzbek (Latin).

## Rules that never bend
- Upload the daily video as **public** (owner's decision, 2026-12-23). Nobody reviews it first, so if any check in step 5 fails and you cannot fix it, upload it as private and tell the owner why. Do not change the visibility of older videos unless he asks.
- One video per date. If today's folder in `videos/` has a `video.json` with a `youtube_id`, stop and say so.
- Windsor.ai's trial plan allows 1 YouTube upload a day (resets at midnight Pacific, 13:00 in Tashkent in winter). If it answers that the limit is reached, nothing was uploaded: send the owner the file, keep `youtube_id: null`, and say so.
- Call the upload once. If it errors or times out, do not call it again: the video may already be there. Record `"youtube_id": "unknown"` and report it.
- No real brands' logos, characters, music, real people or copied footage. No health, legal, money or political advice.
- Never invent statistics, quotes or product features. If a claim depends on how a named product works now, check it on the web or leave it out.
- The repository is public: no tokens, emails or private data.

## Daily job
1. `bash tools/setup.sh`
2. Pick the first unticked topic in `topics.md`. If none is left, write 7 new ones that repeat nothing in `videos/`.
3. Make `videos/<YYYY-MM-DD>-<slug>/` (date in Asia/Tashkent):
   - `script.json`: `voice`, `speed`, `lines: [{s: scene number, x: on-screen text, say: optional spoken form, gap: seconds after}]`. 20-35 seconds in total.
   - `page.html`: 1080x1920, defines `window.render(t)`, reads timings from `__D__`. Everything is a pure function of t.
   - `sfx.json` (optional): `pop`, `thud`, `typing` tied to a line by `cue`, `at` (0-1 of the line), `plus` (seconds).
4. `python3 tools/tts.py <dir>`, then `python3 tools/film.py <dir> test <times>` at each scene's busiest moment. Look at `build/sheet.png`: no overflow, no overlap, no empty window, readable on a phone. Fix, then `python3 tools/film.py <dir> full`.
5. Check `video.mp4`: 1080x1920, has sound, under 100 MB, and frames from the final file look right. Read every on-screen and spoken line once more: correct English, the example is consistent, no rule above is broken.
6. Write `video.json` (same fields as the first video, `youtube_id: null`), tick the topic, commit, push to `main`.
7. Upload with the Windsor.ai connector's `youtube_upload_video`: take the ToolSnack account id from `get_connectors`; `video_url` = `https://raw.githubusercontent.com/abdurazzaqovmuhammad43-blip/youtube-auto/main/videos/<folder>/video.mp4`; `privacy_status: public`, no `publish_at`, `category_id: "28"`, `made_for_kids: false`. Description ends with "Voiceover is AI-generated." and 2-3 hashtags.
8. Save the returned id in `video.json`, commit, push.

## Craft
- First frame already shows the problem, with readable text. First sentence under 3 seconds. No greeting, no "in this video".
- Show a concrete before and after, with a realistic example written out in full.
- Brand: yellow #FFC93C, ink #181829, orange #FF5C38, cream #FFFDF6, Inter Display. Keep text inside x 70-960, y 200-1480 (YouTube's buttons cover the rest).
- Do **not** reuse the first video's chat layout each day. YouTube does not pay for mass-produced templates, so give each topic the visual idea that explains it (a document being marked up, a table filling in, a split screen, a timeline, a checklist). Colours and type stay; staging changes.
- Titles under 60 characters that say the benefit plainly and promise only what the video shows.

## Running test: puzzle openings
The 2026-12-19 Short opened with a puzzle ("One of these AI facts is wrong. Can you tell which?") and had 120 views in about 2 hours, against 3-64 for the four before it. One video proves nothing, so the owner asked to test it.
- The next 3 new Shorts after 2026-12-19 open with a question or puzzle the viewer can try to solve in the first 3 seconds, answered later in the same video. The puzzle must come from the topic, and each one looks different (spot the mistake, which of two, what is missing).
- Add `"hook": "puzzle"` to their `video.json`. Once 3 such files exist, stop forcing it and tell the owner the test is ready to compare.
