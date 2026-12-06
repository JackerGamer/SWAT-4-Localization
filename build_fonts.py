"""Build the Chinese font packages for SWAT 4 (SwatFonts.sch_utx / SwatFonts.tch_utx).

The packages are written directly in the game's Unreal Engine 2 package format
(version 129, licensee 27), in the same layout the game's own TrueTypeFontFactory
produces: DXT5 texture pages plus Font objects with a Unicode character remap.
No ucc run, no copying translations into System/ and no installing fonts is needed.

- Swat*, pix*, pixbd*: rendered from MiSans (Bold, Regular, Demibold) at the
  sizes in FONTS, in cells as high as the English ones.
- SwatLCD*: copied from the game's own SwatFonts.utx (digits only).
- The character set is every character used by the translations of that language,
  base game and expansion together, so one package in Content/Textures serves both.
"""

import argparse
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "fonts"
LANGUAGES = ("sch", "tch")

# Source font for each font family.
SOURCES = {
    "Swat": "MiSans-Bold.ttf",
    "pix": "MiSans-Regular.ttf",
    "pixbd": "MiSans-Demibold.ttf",
}
# (font name, family, cell height, baseline row, em size in pixels).
# Cell heights are those of the English fonts, so GUI layout is unchanged. Text
# boxes only show about the band the English capitals use, so Swat is sized to sit
# around it; pix/pixbd fill their small cells.
FONTS = (
    ("Swat800x600", "Swat", 43, 27, 21),
    ("Swat1024x768", "Swat", 55, 36, 27),
    ("Swat1280x1024", "Swat", 74, 47, 35),
    ("Swat1600x1200", "Swat", 87, 57, 41),
    ("pix800x600", "pix", 13, 10, 11),
    ("pix1024x768", "pix", 15, 11, 12),
    ("pix1280x1024", "pix", 18, 14, 16),
    ("pix1600x1200", "pix", 23, 18, 20),
    ("pixbd800x600", "pixbd", 13, 10, 11),
    ("pixbd1024x768", "pixbd", 15, 11, 12),
    ("pixbd1280x1024", "pixbd", 18, 14, 16),
    ("pixbd1600x1200", "pixbd", 23, 18, 20),
)
LCD_FONTS = ("SwatLCD800x600", "SwatLCD1024x768", "SwatLCD1280x1024", "SwatLCD1600x1200")
# Characters MiSans lacks, drawn with a look-alike glyph.
SUBSTITUTES = {"\u2027": "\u00b7"}  # ‧ hyphenation point -> · middle dot
PAGE_SIZE = 512

# --------------------------------------------------------------------------
# Unreal package format
# --------------------------------------------------------------------------

PACKAGE_TAG = 0x9E2A83C1
FILE_VERSION, LICENSEE_VERSION = 129, 27
# Every object in a SWAT 4 package starts with these 12 bytes, and so does every
# mipmap of a texture.
OBJECT_HEADER = bytes.fromhex("030000000000000001000000")
TEXF_DXT5 = 8
RF_TEXTURE = 0x00070000  # LoadForClient | LoadForServer | LoadForEdit
RF_FONT = 0x000F0004  # ... | Standalone | Public


def compact_index(value):
    sign = 0x80 if value < 0 else 0
    value = abs(value)
    first = sign | (value & 0x3F)
    value >>= 6
    if value:
        first |= 0x40
    out = bytearray([first])
    while value:
        byte = value & 0x7F
        value >>= 7
        if value:
            byte |= 0x80
        out.append(byte)
    return bytes(out)


class Reader:
    def __init__(self, data, pos=0):
        self.data, self.pos = data, pos

    def unpack(self, fmt):
        values = struct.unpack_from(fmt, self.data, self.pos)
        self.pos += struct.calcsize(fmt)
        return values if len(values) > 1 else values[0]

    def index(self):
        first = self.unpack("<B")
        value, shift = first & 0x3F, 6
        more = first & 0x40
        while more:
            byte = self.unpack("<B")
            value |= (byte & 0x7F) << shift
            shift += 7
            more = byte & 0x80
        return -value if first & 0x80 else value

    def name(self):
        length = self.index()  # names in these packages are ASCII
        self.pos += length
        return self.data[self.pos - length:self.pos].decode("latin-1").rstrip("\0")


class Package:
    """Just enough of a package reader to take fonts out of SwatFonts.utx."""

    def __init__(self, path):
        self.data = Path(path).read_bytes()
        r = Reader(self.data)
        if r.unpack("<I") != PACKAGE_TAG:
            raise ValueError(f"{path} is not an Unreal package")
        r.unpack("<HHI")
        name_count, name_offset, export_count, export_offset, import_count, import_offset = r.unpack("<6I")
        r.pos = name_offset
        self.names = []
        for _ in range(name_count):
            self.names.append(r.name())
            r.unpack("<I")
        r.pos = import_offset
        self.imports = []
        for _ in range(import_count):
            r.index()
            class_name = self.names[r.index()]
            r.unpack("<i")
            self.imports.append((class_name, self.names[r.index()]))
        r.pos = export_offset
        self.exports = []
        for _ in range(export_count):
            cls, _, _, name = r.index(), r.index(), r.unpack("<i"), r.index()
            r.unpack("<I")
            size = r.index()
            offset = r.index() if size > 0 else 0
            cls_name = self.imports[-cls - 1][1] if cls < 0 else None
            self.exports.append((cls_name, self.names[name], offset, size))

    def find(self, cls_name, name):
        for i, export in enumerate(self.exports):
            if export[0] == cls_name and export[1].lower() == name.lower():
                return i
        raise KeyError(f"{cls_name} {name} not found")

    def _properties(self, r):
        """Read tagged properties; return {name: first byte of the value}."""
        values = {}
        while (name := self.names[r.index()]) != "None":
            info = r.unpack("<B")
            kind, size_code = info & 0x0F, (info >> 4) & 7
            if kind == 10:
                r.index()
            size = (1, 2, 4, 12, 16)[size_code] if size_code < 5 else r.unpack(("<B", "<H", "<I")[size_code - 5])
            if info & 0x80 and kind != 3:
                r.unpack("<B")
            values.setdefault(name, self.data[r.pos] if size else None)
            r.pos += size
        return values

    def read_font(self, index):
        _, _, offset, _ = self.exports[index]
        r = Reader(self.data, offset + len(OBJECT_HEADER))
        self._properties(r)
        characters = [r.unpack("<4iB") for _ in range(r.index())]
        textures = [r.index() - 1 for _ in range(r.index())]
        kerning = r.unpack("<i")
        remap = [r.unpack("<HH") for _ in range(r.index())]
        if remap:
            raise ValueError("remapped source fonts are not supported")
        return characters, [self.read_texture(t) for t in textures], kerning

    def read_texture(self, index):
        _, _, offset, _ = self.exports[index]
        r = Reader(self.data, offset + len(OBJECT_HEADER))
        if self._properties(r).get("Format") != TEXF_DXT5:
            raise ValueError("only DXT5 texture pages are supported")
        r.index()  # mip count; font pages have one
        r.pos += len(OBJECT_HEADER)
        # Two lazy arrays, each after its end offset: an empty one, then the pixels.
        r.unpack("<i")
        if r.index():
            raise ValueError("unexpected texture data")
        r.unpack("<i")
        size = r.index()
        data = self.data[r.pos:r.pos + size]
        r.pos += size
        width, height = r.unpack("<ii")
        return width, height, data


class PackageWriter:
    """Writes fonts the way the game's TrueTypeFontFactory saves them."""

    def __init__(self, package_name):
        self.names = {}
        for name in ("None", "Core", "Engine", "Package", "Class", "Texture", "Font", package_name,
                     "bAlphaTexture", "LODSet", "Format", "UBits", "VBits",
                     "USize", "VSize", "UClamp", "VClamp"):
            self.name(name)
        self.textures = []  # (name, font number, width, height, dxt5 data)
        self.fonts = []  # (name, characters, texture numbers, kerning, remap)

    def name(self, text):
        return self.names.setdefault(text, len(self.names))

    def add_font(self, name, characters, pages, kerning=0, remap=()):
        font_number = len(self.fonts)
        first = len(self.textures)
        for i, (width, height, data) in enumerate(pages):
            self.textures.append((f"{name}_Page{page_suffix(i)}", font_number, width, height, data))
        self.fonts.append((name, characters, list(range(first, len(self.textures))), kerning, list(remap)))
        self.name(name)
        for texture in self.textures[first:]:
            self.name(texture[0])

    def _property(self, name, info, value=b""):
        return compact_index(self.names[name]) + bytes([info]) + value

    def _texture_data(self, base, width, height, data):
        ubits, vbits = width.bit_length() - 1, height.bit_length() - 1
        out = bytearray(OBJECT_HEADER)
        out += self._property("bAlphaTexture", 0xD3, b"\0")
        out += self._property("LODSet", 0x01, b"\0")
        out += self._property("Format", 0x01, bytes([TEXF_DXT5]))
        out += self._property("UBits", 0x01, bytes([ubits]))
        out += self._property("VBits", 0x01, bytes([vbits]))
        for name, value in (("USize", width), ("VSize", height), ("UClamp", width), ("VClamp", height)):
            out += self._property(name, 0x22, struct.pack("<i", value))
        out += compact_index(self.names["None"])
        out += compact_index(1)  # one mipmap
        out += OBJECT_HEADER
        # Two lazy arrays, each preceded by the file offset just past it: an empty
        # one, then the pixel data.
        out += struct.pack("<i", base + len(out) + 5) + compact_index(0)
        count = compact_index(len(data))
        out += struct.pack("<i", base + len(out) + 4 + len(count) + len(data)) + count + data
        out += struct.pack("<iiBB", width, height, ubits, vbits)
        return bytes(out)

    def _font_data(self, characters, textures, kerning, remap):
        out = bytearray(OBJECT_HEADER)
        out += compact_index(self.names["None"])
        out += compact_index(len(characters))
        for character in characters:
            out += struct.pack("<4iB", *character)
        out += compact_index(len(textures))
        for texture in textures:
            out += compact_index(texture + 1)
        out += struct.pack("<i", kerning)
        out += compact_index(len(remap))
        for pair in remap:
            out += struct.pack("<HH", *pair)
        out += struct.pack("<I", 1 if remap else 0)
        return bytes(out)

    def save(self, path):
        # Exports: all texture pages, then the fonts. Imports: -1 Engine, -2 Texture, -3 Font.
        name_table = bytearray()
        for text in self.names:
            flags = 0x04070410 if text in ("None", "Package", "Class") else (
                0x04070010 if text in ("Core", "Engine", "Texture") else 0x00070010)
            name_table += compact_index(len(text) + 1) + text.encode("latin-1") + b"\0" + struct.pack("<I", flags)
        header_size = 64
        body = bytearray()
        entries = []
        font_base = len(self.textures)
        for name, font, width, height, data in self.textures:
            offset = header_size + len(name_table) + len(body)
            serial = self._texture_data(offset, width, height, data)
            entries.append((-2, font_base + font + 1, name, RF_TEXTURE, len(serial), offset))
            body += serial
        for name, characters, textures, kerning, remap in self.fonts:
            offset = header_size + len(name_table) + len(body)
            serial = self._font_data(characters, textures, kerning, remap)
            entries.append((-3, 0, name, RF_FONT, len(serial), offset))
            body += serial
        import_offset = header_size + len(name_table) + len(body)
        imports = bytearray()
        for class_package, class_name, outer, name in (("Core", "Package", 0, "Engine"),
                                                       ("Core", "Class", -1, "Texture"),
                                                       ("Core", "Class", -1, "Font")):
            imports += (compact_index(self.names[class_package]) + compact_index(self.names[class_name])
                        + struct.pack("<i", outer) + compact_index(self.names[name]))
        export_offset = import_offset + len(imports)
        exports = bytearray()
        for cls, outer, name, flags, size, offset in entries:
            exports += (compact_index(cls) + compact_index(0) + struct.pack("<i", outer)
                        + compact_index(self.names[name]) + struct.pack("<I", flags)
                        + compact_index(size) + compact_index(offset))
        content = bytes(name_table + body + imports + exports)
        guid = hashlib.md5(content).digest()
        header = struct.pack("<IHHI6I", PACKAGE_TAG, FILE_VERSION, LICENSEE_VERSION, 1,
                             len(self.names), header_size, len(entries), export_offset,
                             3, import_offset)
        header += guid + struct.pack("<iii", 1, len(entries), len(self.names))
        assert len(header) == header_size
        Path(path).write_bytes(header + content)


def page_suffix(number):
    """A, B, ..., Z, BA, BB, ... like the factory's page names."""
    suffix = ""
    while True:
        suffix = chr(ord("A") + number % 26) + suffix
        number //= 26
        if not number:
            return suffix


# --------------------------------------------------------------------------
# DXT5
# --------------------------------------------------------------------------

def encode_dxt5(alpha):
    """Encode an alpha mask as DXT5 with white color, so edges never darken."""
    height, width = alpha.shape
    blocks = (alpha.reshape(height // 4, 4, width // 4, 4).swapaxes(1, 2)
              .reshape(-1, 16).astype(np.int32))
    low, high = blocks.min(1), blocks.max(1)
    # Mode 1: a0 = max > a1 = min, six interpolated levels.
    weights = np.array([0, 7, 6, 5, 4, 3, 2, 1])  # weight of a0 for indexes 0..7
    palette8 = (weights * high[:, None] + (7 - weights) * low[:, None] + 3) // 7
    palette8[:, 0], palette8[:, 1] = high, low
    # Mode 2: a0 = min <= a1 = max of the in-between values, plus exact 0 and 255.
    mid = np.where((blocks > 0) & (blocks < 255), blocks, -1)
    has_mid = (mid >= 0).any(1)
    mid_high = np.where(has_mid, mid.max(1), 255)
    mid_low = np.where(has_mid, np.where(mid >= 0, mid, 999).min(1), 0)
    weights6 = np.array([5, 0, 4, 3, 2, 1, 0, 0])
    palette6 = (weights6 * mid_low[:, None] + (5 - weights6) * mid_high[:, None] + 2) // 5
    palette6[:, 0], palette6[:, 1], palette6[:, 6], palette6[:, 7] = mid_low, mid_high, 0, 255

    def fit(palette):
        distance = np.abs(blocks[:, :, None] - palette[:, None, :])
        index = distance.argmin(2)
        return index, (np.take_along_axis(distance, index[:, :, None], 2)[:, :, 0] ** 2).sum(1)

    index8, error8 = fit(palette8)
    index6, error6 = fit(palette6)
    use6 = error6 < error8
    flat = high == low  # a0 == a1 == the value, every index 0
    a0 = np.where(flat, high, np.where(use6, mid_low, high))
    a1 = np.where(flat, high, np.where(use6, mid_high, low))
    index = np.where(use6[:, None], index6, index8)
    index[flat] = 0
    bits = (index.astype(np.uint64) << (3 * np.arange(16, dtype=np.uint64))).sum(1)
    out = np.zeros((len(blocks), 16), np.uint8)
    out[:, 0], out[:, 1] = a0, a1
    for i in range(6):
        out[:, 2 + i] = (bits >> np.uint64(8 * i)) & np.uint64(0xFF)
    out[:, 8:12] = 0xFF  # color endpoints: white, white
    return out.tobytes()


# --------------------------------------------------------------------------
# Glyphs
# --------------------------------------------------------------------------

def find_font_file(name, font_dirs):
    for directory in font_dirs:
        path = Path(directory) / name
        if path.is_file():
            return path
    raise SystemExit(f"Cannot find {name}. Install MiSans or pass --font-dir.")


def used_characters(language):
    characters = set()
    for path in (ROOT / language).rglob(f"*.{language}"):
        characters.update(path.read_text(encoding="utf-16"))
    return {c for c in characters if c >= " " and ord(c) <= 0xFFFF}


def render_font(name, source, cell, baseline, em, characters):
    """Render every character into a cell `cell` pixels high; return glyph images."""
    font = ImageFont.truetype(str(source), em)
    cmap = TTFont(source, lazy=True).getBestCmap()
    glyphs, missing, clipped = {}, [], []
    for code in sorted(set(range(32, 256)) | {ord(c) for c in characters}):
        character = chr(code)
        drawn = SUBSTITUTES.get(character, character)
        if ord(drawn) not in cmap:
            if code >= 256 or character in characters:
                missing.append(character)
            continue
        advance = max(1, round(font.getlength(drawn)))
        left, _, right, _ = font.getbbox(drawn, anchor="ls")
        origin = max(0, -left)
        width = max(advance, right + origin, 1)
        pad = em
        canvas = Image.new("L", (width + 2 * pad, cell + 2 * pad))
        ImageDraw.Draw(canvas).text((pad + origin, pad + baseline), drawn, font=font, fill=255, anchor="ls")
        pixels = np.array(canvas)
        image = pixels[pad:pad + cell, pad:pad + width]
        if pixels.sum() != image.sum() and (code < 128 or character in characters):
            clipped.append(character)
        glyphs[code] = image
    if missing:
        raise SystemExit(f"{name}: {source.name} has no glyph for: {''.join(missing)}")
    if clipped:
        print(f"  warning: {name}: clipped {''.join(clipped)}", file=sys.stderr)
    return glyphs


def pack_pages(glyphs, cell):
    """Place glyphs in rows on DXT5 pages; return Characters entries, remap and pages."""
    codes = sorted(glyphs)
    pages, placements = [], {}
    canvas, x, y = None, 1, 1
    for code in codes:
        image = glyphs[code]
        width = image.shape[1]
        if canvas is None or x + width + 1 > PAGE_SIZE:
            x, y = 1, (y + cell + 1 if canvas is not None else 1)
        if canvas is None or y + cell + 1 > PAGE_SIZE:
            canvas = np.zeros((PAGE_SIZE, PAGE_SIZE), np.uint8)
            pages.append(canvas)
            x, y = 1, 1
        canvas[y:y + cell, x:x + width] = image
        placements[code] = (x, y, width, cell, len(pages) - 1)
        x += width + 1
    if len(pages) > 256:
        raise SystemExit("too many texture pages; increase PAGE_SIZE")
    # Trim the last page to the rows in use.
    used = y + cell + 1
    height = 4
    while height < used:
        height *= 2
    pages[-1] = pages[-1][:height]
    # Characters 0-255 keep their own index; the rest follow in code order.
    blank = placements[32]
    order = list(range(256)) + [code for code in codes if code >= 256]
    characters = [placements.get(code, blank) for code in order]
    remap = [(code, index) for index, code in enumerate(order)]
    encoded = [(PAGE_SIZE, page.shape[0], encode_dxt5(page)) for page in pages]
    return characters, remap, encoded


# --------------------------------------------------------------------------

def build(language, original, font_dirs):
    characters = used_characters(language)
    writer = PackageWriter("SwatFonts")
    for name in LCD_FONTS:
        lcd_characters, lcd_pages, kerning = original.read_font(original.find("Font", name))
        writer.add_font(name, lcd_characters, lcd_pages, kerning)
    sources = {family: find_font_file(file, font_dirs) for family, file in SOURCES.items()}
    for name, family, cell, baseline, em in FONTS:
        glyphs = render_font(name, sources[family], cell, baseline, em, characters)
        font_characters, remap, pages = pack_pages(glyphs, cell)
        writer.add_font(name, font_characters, pages, 0, remap)
        print(f"  {name}: {len(font_characters)} characters, {len(pages)} pages")
    OUTPUT_DIR.mkdir(exist_ok=True)
    output = OUTPUT_DIR / f"SwatFonts.{language}_utx"
    writer.save(output)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("languages", nargs="*", choices=LANGUAGES, default=LANGUAGES,
                        help="languages to build (default: all)")
    parser.add_argument("--game", type=Path, default=os.environ.get("SWAT4_DIR"),
                        help="SWAT 4 install folder, containing Content/ (or set SWAT4_DIR)")
    parser.add_argument("--font-dir", type=Path, action="append", default=[],
                        help="folder with the MiSans .ttf files (searched first)")
    parser.add_argument("--install", action="store_true",
                        help="copy the packages into the game's Content/Textures")
    args = parser.parse_args()
    if not args.game:
        parser.error("pass --game with the SWAT 4 folder, or set SWAT4_DIR")
    original_path = Path(args.game) / "Content" / "Textures" / "SwatFonts.utx"
    if not original_path.is_file():
        parser.error(f"{original_path} not found")
    font_dirs = [*args.font_dir,
                 Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts",
                 Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"]
    original = Package(original_path)
    for language in dict.fromkeys(args.languages):
        print(f"{language}:")
        output = build(language, original, font_dirs)
        print(f"  -> {output}")
        if args.install:
            # The expansion finds the package in Content/Textures too.
            target = original_path.parent / output.name
            shutil.copy2(output, target)
            print(f"  -> {target}")


if __name__ == "__main__":
    main()
