# IMD PICKS X banner

The upload-ready banner is `artifacts/image.png` (1500 × 500 pixels, PNG).

It uses original AI-generated hockey artwork, composed with a navy negative-space field and the supplied mint accent. The mask carries small soccer and MMA scenes; mint flight traces connect the puck and glove. The required copy is typeset over the artwork in Space Grotesk Bold, Space Grotesk Medium and IBM Plex Mono. The latter provides the monospaced IMD.FUN reference.

The delivered PNG was reviewed at 375 × 125 pixels with a lower-left circular profile-photo overlay. The domain, goalie eyes and puck remain visible, and the copy clears the circle. No requested visual element is known to be missing. The art is generated rather than licensed event photography; fine mask-paint details naturally become less distinct at small display size.

To rebuild the banner locally, run `python3 make_banner.py` (requires Pillow). The input artwork and font files are in `assets/`; the font licenses are included alongside them. The 375 × 125 preview used for review is scratch output and is not part of the deliverable.
