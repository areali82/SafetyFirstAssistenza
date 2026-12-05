from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
logo = Image.open(root / "safetyfirst-logo.png").convert("RGBA")
# Preserve the original artwork, including its background.
assets = root / "flutter/assets"
for name in ("logo.png", "logo_light.png", "logo_dark.png"):
    logo.save(assets / name)
# The circular brand symbol is located at the right of the supplied wordmark.
w, h = logo.size
symbol = logo.crop((int(w * 0.72), 0, w, h))
symbol.thumbnail((240, 240), Image.Resampling.LANCZOS)
icon = Image.new("RGBA", (256, 256), (255, 255, 255, 255))
icon.alpha_composite(symbol, ((256-symbol.width)//2, (256-symbol.height)//2))
icon.save(assets / "icon.png")
icon.save(root / "flutter/windows/runner/resources/app_icon.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
