import os
import math
from PIL import Image, ImageDraw

os.makedirs("assets/icons", exist_ok=True)
os.makedirs("assets/wallpaper", exist_ok=True)

def create_wallpaper_fire(path, width=1280, height=720):
    img = Image.new("RGB", (width, height), (12, 8, 10))
    draw = ImageDraw.Draw(img)
    cx, cy = width // 2, height // 2
    max_r = int(math.hypot(cx, cy))
    for r in range(max_r, 0, -4):
        ratio = 1.0 - (r / max_r)
        red = int(12 + (190 * (ratio ** 2.2)))
        green = int(8 + (45 * (ratio ** 3.0)))
        blue = int(10 + (12 * (ratio ** 3.5)))
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(red, green, blue))
    flame_outer = [(cx, cy - 150), (cx + 95, cy + 20), (cx + 45, cy + 120), (cx, cy + 75), (cx - 45, cy + 120), (cx - 95, cy + 20)]
    flame_inner = [(cx, cy - 85), (cx + 50, cy + 25), (cx, cy + 95), (cx - 50, cy + 25)]
    draw.polygon(flame_outer, fill=(235, 55, 18))
    draw.polygon(flame_inner, fill=(255, 165, 20))
    img.save(path, "PNG")

def create_wallpaper_lava(path, width=1280, height=720):
    img = Image.new("RGB", (width, height), (18, 6, 6))
    draw = ImageDraw.Draw(img)
    for y in range(height):
        ratio = y / height
        r = int(20 + 210 * (ratio ** 1.6))
        g = int(5 + 90 * (ratio ** 2.4))
        b = int(8 + 15 * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    cx, cy = width // 2, height // 2
    draw.polygon([(cx - 140, cy + 110), (cx, cy - 130), (cx + 140, cy + 110)], fill=(25, 10, 12), outline=(255, 140, 20))
    img.save(path, "PNG")

def create_wallpaper_ember_grid(path, width=1280, height=720):
    img = Image.new("RGB", (width, height), (14, 10, 14))
    draw = ImageDraw.Draw(img)
    for x in range(0, width, 64):
        draw.line([(x, 0), (x, height)], fill=(45, 16, 18), width=1)
    for y in range(0, height, 64):
        draw.line([(0, y), (width, y)], fill=(45, 16, 18), width=1)
    cx, cy = width // 2, height // 2
    draw.ellipse((cx - 140, cy - 140, cx + 140, cy + 140), outline=(235, 65, 20), width=6)
    draw.ellipse((cx - 100, cy - 100, cx + 100, cy + 100), outline=(255, 165, 30), width=3)
    img.save(path, "PNG")

def create_icon(path, bg_color, ring_color, inner_shape):
    size = 128
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((8, 8, 120, 120), radius=28, fill=bg_color, outline=ring_color, width=5)
    if inner_shape == "chrome":
        draw.ellipse((32, 32, 96, 96), fill=(255, 90, 20), outline=(255, 210, 60), width=6)
        draw.ellipse((48, 48, 80, 80), fill=(25, 15, 20), outline=(255, 255, 255), width=3)
    elif inner_shape == "store":
        draw.rectangle((38, 50, 90, 96), fill=(255, 130, 20), outline=(255, 230, 120), width=3)
        draw.arc((46, 30, 82, 66), start=180, end=360, fill=(255, 230, 120), width=5)
    elif inner_shape == "fireai":
        draw.polygon([(64, 24), (96, 74), (76, 102), (64, 86), (52, 102), (32, 74)], fill=(255, 75, 15))
        draw.polygon([(64, 46), (80, 76), (64, 96), (48, 76)], fill=(255, 200, 40))
    elif inner_shape == "dragon":
        draw.polygon([(34, 92), (64, 28), (94, 92), (64, 72)], fill=(255, 60, 20), outline=(255, 190, 50))
    elif inner_shape == "wallpaper":
        draw.rectangle((32, 38, 96, 90), fill=(40, 18, 20), outline=(255, 160, 40), width=4)
        draw.polygon([(36, 86), (56, 58), (72, 76), (82, 64), (92, 86)], fill=(235, 65, 20))
        draw.ellipse((72, 46, 84, 58), fill=(255, 210, 60))
    img.save(path, "PNG")

create_wallpaper_fire("assets/wallpaper/dragon-fire.png")
create_wallpaper_lava("assets/wallpaper/dragon-lava.png")
create_wallpaper_ember_grid("assets/wallpaper/dragon-grid.png")
create_icon("assets/icons/dragon-logo.png", (24, 12, 14, 255), (230, 50, 20, 255), "dragon")
create_icon("assets/icons/chrome.png", (30, 14, 14, 255), (255, 110, 25, 255), "chrome")
create_icon("assets/icons/dragon-store.png", (28, 16, 12, 255), (245, 145, 30, 255), "store")
create_icon("assets/icons/fire-ai.png", (35, 10, 12, 255), (255, 65, 20, 255), "fireai")
create_icon("assets/icons/wallpaper-app.png", (30, 14, 16, 255), (255, 140, 30, 255), "wallpaper")
