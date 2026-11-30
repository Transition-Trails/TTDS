# Build With Me renderer (Penny's Expedition)

Renders a Build With Me picture track from a production handoff, in the Penny's Expedition design.

- `scenes_tk01.py` — the shot list for Trail Kit 01: one entry per shot with its start time (from the narration SRT exported from Descript), layout and content. Copy it as `scenes.py` for a new kit.
- `render.py` — renders each shot to a 1920 x 1080 PNG with Playwright and Chrome (Poppins and Open Sans). Layouts: intro, beat, classic, guide, side, step, kit, outro.
- `assemble.py` — turns the PNGs into one 30 fps MP4 with ffmpeg, frame-exact to the shot times, and lays screen-recording clips into the Step frame, sped or slowed to fit the narration.

Captions are not rendered: the bottom 180 px stays clear for Descript's captions. Paths are set for the Claude workspace; change `MEDIA` and `OUT` for another machine.
