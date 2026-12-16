from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path.cwd()
post_dir = root / "assets" / "img" / "posts"
post_dir.mkdir(parents=True, exist_ok=True)

source = Image.open(root / "image" / "Pasted image.png").convert("RGB")
source.thumbnail((512, 512))
avatar = Image.new("RGB", (512, 512), "#10131a")
avatar.paste(source, ((512 - source.width) // 2, (512 - source.height) // 2))
(root / "assets" / "img").mkdir(parents=True, exist_ok=True)
avatar.save(root / "assets" / "img" / "avatar.jpeg", "JPEG", quality=92)

font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
title_font = ImageFont.truetype(font, 44)
subtitle_font = ImageFont.truetype(font, 22)
items = [
    ("tryhackme-web-lab", "TRYHACKME WRITEUP", "Recon • Enumeration • Exploitation", "#0b1220", "#22d3ee"),
    ("htb-linux-lab", "HTB MACHINE WRITEUP", "Enumeration • Exploitation • Privilege Escalation", "#1a1025", "#a78bfa"),
    ("idor-writeup", "WEB SECURITY WRITEUP", "Authorization • Validation • Remediation", "#101c16", "#34d399"),
]
for name, title, subtitle, background, accent in items:
    image = Image.new("RGB", (1200, 630), background)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1200, 18), fill=accent)
    draw.text((70, 220), title, font=title_font, fill="#f8fafc")
    draw.text((70, 300), subtitle, font=subtitle_font, fill=accent)
    image.save(post_dir / f"{name}.png", "PNG")
