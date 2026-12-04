"""ドット絵を生成するスクリプト。

python3 tools/pixel.py で public/images/pixel/ に PNG を書き出す。
絵は文字のマス目で描く。1文字 = 1ピクセル、'.' は透明。
色を足すときは PALETTE に1文字を追加する。
"""
import os
import random
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images", "pixel")

PALETTE = {
    ".": None,
    "k": (24, 20, 20),      # 輪郭
    "w": (248, 248, 240),   # 白
    "o": (232, 140, 40),    # 狐のオレンジ
    "O": (184, 92, 24),     # 狐の影
    "g": (72, 168, 72),     # 草
    "G": (48, 128, 56),     # 草の影
    "l": (112, 200, 88),    # 草のハイライト
    "t": (32, 96, 48),      # 木の葉
    "T": (24, 64, 32),      # 木の葉の影
    "b": (112, 72, 40),     # 木の幹・木材
    "d": (200, 168, 104),   # 道
    "D": (168, 136, 80),    # 道の影
    "r": (208, 64, 56),     # 屋根・赤い花
    "R": (150, 40, 40),     # 屋根の影
    "y": (248, 200, 56),    # 黄色
    "s": (208, 208, 208),   # 壁
    "S": (150, 150, 160),   # 壁の影
    "n": (56, 72, 168),     # 紺
    "c": (120, 200, 248),   # 水色
    "p": (240, 128, 168),   # ピンクの花
}


def sprite(rows):
    h, w = len(rows), len(rows[0])
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == w, (y, row)
        for x, ch in enumerate(row):
            c = PALETTE[ch]
            if c:
                im.putpixel((x, y), c + (255,))
    return im


FOX = sprite([
    "................",
    "..k.......k.....",
    ".kok.....kok....",
    ".kook...kook....",
    ".koooooooook....",
    "kooookoookoook..",
    "koooooooooooook.",
    ".kwwooooooowwk..",
    "..kwwwwkwwwwk...",
    "...kwwwwwwwk....",
    "..koowwwwwook.k.",
    "..koowwwwwookok.",
    "..koooowooookok.",
    "..kOoookoooOkok.",
    "..kkOk.k.kOkkwk.",
    "...kk.....kk.k..",
])

TREE = sprite([
    "......kkkk......",
    "....kkttttkk....",
    "...kttttltttk...",
    "..ktttltttttTk..",
    "..kttttttttTTk..",
    ".ktltttttttttTk.",
    ".kttttttltttTTk.",
    ".kTtttttttttTTk.",
    "..kTTttttTTTTk..",
    "...kTTTTTTTTk...",
    "....kkkbbkkk....",
    "......kbbk......",
    "......kbbk......",
    "......kbbk......",
    ".....kbbbbk.....",
    "......kkkk......",
])

HOUSE = sprite([
    "......kkkk......",
    ".....krrrrk.....",
    "....krrrrrrk....",
    "...krrrrrrrrk...",
    "..krrrrrrrrrrk..",
    ".krRRRRRRRRRRrk.",
    "kkkkkkkkkkkkkkkk",
    ".kssssssssssssk.",
    ".kssccsssskksSk.",
    ".ksscccssskbkSk.",
    ".kssssssssbbkSk.",
    ".ksssssssskbkSk.",
    ".kSSSSSSSSkbkSk.",
    ".kkkkkkkkkkkkkk.",
    "................",
    "................",
])

SIGN = sprite([
    "................",
    "................",
    "................",
    "..kkkkkkkkkkkk..",
    "..kbbbbbbbbbbk..",
    "..kbkkbbkkkbbk..",
    "..kbbbbbbbbbbk..",
    "..kbkkkbbkkbbk..",
    "..kbbbbbbbbbbk..",
    "..kkkkkbbkkkkk..",
    "......kbbk......",
    "......kbbk......",
    "......kbbk......",
    "......kbbk......",
    ".....kkkkkk.....",
    "................",
])

FLOWERS = sprite([
    "................",
    "................",
    "...r............",
    "..ryr.......p...",
    "...r.......pyp..",
    "...G........p...",
    "...G........G...",
    "................",
    "........y.......",
    ".......yry......",
    "........y.......",
    "........G.......",
    "................",
    "................",
    "................",
    "................",
])

# 作品のアイテムアイコン
ITEM_EYE = sprite([
    "................",
    "................",
    "................",
    ".....kkkkkk.....",
    "...kkwwwwwwkk...",
    "..kwwwwnnwwwwk..",
    ".kwwwwnnnnwwwwk.",
    "kwwwwnnkknnwwwwk",
    "kwwwwnnkknnwwwwk",
    ".kwwwwnnnnwwwwk.",
    "..kwwwwnnwwwwk..",
    "...kkwwwwwwkk...",
    ".....kkkkkk.....",
    "................",
    "................",
    "................",
])

ITEM_MAP = sprite([
    "................",
    ".kkkkkkkkkkkkkk.",
    ".kddddddddddddk.",
    ".kdgggddddcccdk.",
    ".kdggdddddcccdk.",
    ".kddddkkddddddk.",
    ".kdddkrrkdddddk.",
    ".kdddkrrkddkkdk.",
    ".kddddkkdddkydk.",
    ".kdddddkdddkydk.",
    ".kddDddddkkkydk.",
    ".kdDDDdddkkkddk.",
    ".kddDddddddddDk.",
    ".kddddddddddDDk.",
    ".kkkkkkkkkkkkkk.",
    "................",
])

ITEM_PHONE = sprite([
    "................",
    ".....kkkkkk.....",
    "....kSSSSSSk....",
    "....kSkkkkSk....",
    "....kSkcckSk....",
    "....kSkcgkSk....",
    "....kSkgggSk....",
    "....kSkyccSk....",
    "....kSkcckSk....",
    "....kSkkkkSk....",
    "....kSSkkSSk....",
    "....kSSSSSSk....",
    ".....kkkkkk.....",
    "................",
    "................",
    "................",
])

# 受賞のアイコン
TROPHY = sprite([
    "................",
    "..kkkkkkkkkkkk..",
    ".kkyyyyyyyyyykk.",
    "kykywyyyyyyykyk.",
    "kyk.kwyyyyyk.yk.",
    "kyk.kwyyyyyk.yk.",
    ".kykkwyyyyykkyk.",
    "..kkkyyyyyyykk..",
    "....kkyyyyykk...",
    "......kyyk......",
    "......kyyk......",
    ".....kyyyyk.....",
    "....kbbbbbbk....",
    "....kbyyyybk....",
    "....kkkkkkkk....",
    "................",
])

MEDAL = sprite([
    "................",
    "...kkk....kkk...",
    "...krnk..knrk...",
    "....krnkknrk....",
    ".....krnnrk.....",
    "......kkkk......",
    ".....kyyyyk.....",
    "....kyywwyyk....",
    "...kyywyyyyyk...",
    "...kyyyyyyyyk...",
    "...kyyyyyyyyk...",
    "....kyyyyyyk....",
    ".....kyyyyk.....",
    "......kkkk......",
    "................",
    "................",
])


def grass_tile(rng):
    im = Image.new("RGBA", (16, 16), PALETTE["g"] + (255,))
    for _ in range(10):
        x, y = rng.randrange(16), rng.randrange(15)
        im.putpixel((x, y), PALETTE["G"] + (255,))
        im.putpixel((x, y + 1), PALETTE["l"] + (255,))
    return im


def path_tile(rng):
    im = Image.new("RGBA", (16, 16), PALETTE["d"] + (255,))
    for _ in range(8):
        im.putpixel((rng.randrange(16), rng.randrange(16)), PALETTE["D"] + (255,))
    return im


def field():
    """冒頭のフィールド画面。20 x 6 マス（320 x 96 px）。"""
    rng = random.Random(621)
    cols, rows = 20, 6
    im = Image.new("RGBA", (cols * 16, rows * 16))
    for r in range(rows):
        for c in range(cols):
            tile = path_tile(rng) if r == 4 else grass_tile(rng)
            im.paste(tile, (c * 16, r * 16))
    for c in [0, 1, 2, 5, 13, 16, 17, 18, 19]:
        im.alpha_composite(TREE, (c * 16, 0))
    for c in [0, 18]:
        im.alpha_composite(TREE, (c * 16, 16))
    im.alpha_composite(HOUSE, (3 * 16, 2 * 16))
    im.alpha_composite(HOUSE, (14 * 16, 2 * 16))
    im.alpha_composite(SIGN, (11 * 16, 3 * 16))
    for c, r in [(7, 2), (9, 3), (12, 1), (17, 3), (2, 5), (15, 5)]:
        im.alpha_composite(FLOWERS, (c * 16, r * 16))
    return im


def save(im, name, scale):
    os.makedirs(OUT, exist_ok=True)
    big = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    big.save(os.path.join(OUT, name))


if __name__ == "__main__":
    save(field(), "field.png", 1)
    save(FOX, "fox.png", 1)
    save(ITEM_EYE, "item-eye.png", 1)
    save(ITEM_MAP, "item-map.png", 1)
    save(ITEM_PHONE, "item-phone.png", 1)
    save(TROPHY, "award-trophy.png", 1)
    save(MEDAL, "award-medal.png", 1)
    print("written to", os.path.abspath(OUT))
