from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
path = ROOT / "artifacts/image.png"
image = Image.open(ROOT / "assets/goalie-artwork.png").convert("RGB")
image = image.resize((1500, 500), Image.Resampling.LANCZOS)
draw = ImageDraw.Draw(image)

space = ImageFont.truetype(str(ROOT / "assets/fonts/SpaceGrotesk.ttf"), 48)
space.set_variation_by_axes([700])
mono = ImageFont.truetype(str(ROOT / "assets/fonts/IBMPlexMono-Regular.ttf"), 18)
tag = ImageFont.truetype(str(ROOT / "assets/fonts/SpaceGrotesk.ttf"), 34)
tag.set_variation_by_axes([500])

# Small mint index mark and rule anchor the three lines without adding copy.
draw.rounded_rectangle((360, 158, 367, 165), radius=3, fill="#40E5AC")
draw.rounded_rectangle((378, 161, 562, 163), radius=1, fill="#40E5AC")
draw.text((358, 177), "IMDPICKS.COM", font=space, fill="#F4F7F5", stroke_width=0)
draw.text((361, 240), "Beyond the Odds.", font=tag, fill="#40E5AC")
draw.text((362, 293), "Sports predictions powered by", font=mono, fill="#E5ECEB")
draw.text((362, 318), "the IMD Swarm", font=mono, fill="#E5ECEB")

image.save(path, format="PNG", optimize=True)
