# 16x16 픽셀 텍스처 생성 (직접 만든 노이즈, 마크 원본 아님). 실행: python gen_textures.py
import random
from pathlib import Path
from PIL import Image

OUT = Path(__file__).parent / "img"
OUT.mkdir(exist_ok=True)


def noise(colors, seed, top=None, top_rows=0):
    rnd = random.Random(seed)
    img = Image.new("RGB", (16, 16))
    for y in range(16):
        for x in range(16):
            pal = colors
            # 풀 블록 옆면: 위쪽 몇 줄 + 들쭉날쭉하게 아래로 흘러내린 풀
            if top and (y < top_rows or (y == top_rows and rnd.random() < 0.5)
                        or (y == top_rows + 1 and rnd.random() < 0.2)):
                pal = top
            img.putpixel((x, y), rnd.choice(pal))
    return img


DIRT = [(134, 96, 67), (121, 85, 58), (150, 108, 74), (108, 76, 52), (185, 133, 92)]
GRASS = [(93, 156, 59), (106, 170, 64), (81, 139, 50), (121, 192, 72)]
STONE = [(125, 125, 125), (116, 116, 116), (136, 136, 136), (104, 104, 104), (143, 143, 143)]

noise(DIRT, 1).save(OUT / "dirt.png")
noise(DIRT, 2, GRASS, 3).save(OUT / "grass_side.png")
noise(STONE, 3).save(OUT / "stone.png")
print("ok", list(OUT.iterdir()))
