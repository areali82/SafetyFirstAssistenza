from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
logo = Image.open(root / "safetyfirst-logo.png").convert("RGBA")
# Preserve the original artwork, including its background.
assets = root / "flutter/assets"
for name in ("logo.png", "logo_light.png", "logo_dark.png"):
    logo.save(assets / name)
# The supplied artwork is already a complete circular logo.
symbol = logo.copy()
symbol.thumbnail((224, 224), Image.Resampling.LANCZOS)
icon = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
icon.alpha_composite(symbol, ((256-symbol.width)//2, (256-symbol.height)//2))
icon.save(assets / "icon.png")
sizes = [(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)]
icon.save(root / "flutter/windows/runner/resources/app_icon.ico", sizes=sizes)
icon.save(root / "res/icon.ico", sizes=sizes)
