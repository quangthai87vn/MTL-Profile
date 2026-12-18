"""Validate MTL public data and render JavaScript, CSS and the README palette."""

import argparse
from datetime import date
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import struct
import sys

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def unique_keys(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError(f"Trùng khóa JSON {key}")
        record[key] = value
    return record


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def luminance(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return sum(a * b for a, b in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first, second):
    dark, light = sorted((luminance(first), luminance(second)))
    return (light + 0.05) / (dark + 0.05)


def validate(data, root=ROOT, production=False):
    schema = read_json(root / "schema/mtl.schema.json")
    Draft202012Validator.check_schema(schema)
    schema_check = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = [f"{err.json_path} — {err.message}" for err in schema_check.iter_errors(data)]
    if errors:
        raise ValueError("\n".join(errors))
    if production and data["status"] != "approved":
        raise ValueError("Bản nháp chưa được phép đưa vào ứng dụng chính thức.")
    retail = data["retail"]
    if date.fromisoformat(retail["checkedAt"]) > date.fromisoformat(data["updatedAt"]):
        raise ValueError("Ngày đối chiếu sau ngày cập nhật.")
    ids = [item["id"] for item in retail["offerings"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Trùng mã sản phẩm hoặc dịch vụ.")
    for key, brand in data["brands"].items():
        logo = brand["logo"]
        path = root / logo["path"]
        if logo["path"] != f"assets/{key}.png" or path.is_symlink():
            raise ValueError(f"Đường dẫn logo sai cho {key}")
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != logo["sha256"]:
            raise ValueError(f"SHA-256 không khớp cho {key}")
        if not raw.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") or len(raw) < 24:
            raise ValueError(f"Thiếu tiêu đề PNG cho {key}")
        if struct.unpack(">II", raw[16:24]) != (logo["width"], logo["height"]):
            raise ValueError(f"Kích thước PNG sai cho {key}")
    theme = data["theme"]
    if theme["spacingPx"] != sorted(theme["spacingPx"]):
        raise ValueError("Thang khoảng cách phải tăng dần.")
    colors = theme["colors"]
    for fg in ("primary", "ink", "muted", "money", "link", "success", "warning"):
        for bg in ("surface", "canvas"):
            ratio = contrast(colors[fg], colors[bg])
            if ratio < 4.5:
                raise ValueError(f"Độ tương phản {fg}/{bg} chỉ đạt {ratio:.2f} trên 1.")


def css(theme):
    lines = ["/* Generated from data/mtl.json by scripts/build.py */", ":root {"]
    for key, value in theme["colors"].items():
        name = re.sub(r"([A-Z])", r"-\1", key).lower()
        lines.append(f"  --mtl-{name}: {value};")
    lines.extend([f'  --mtl-font: {theme["font"]};', f'  --mtl-radius: {theme["radiusPx"]}px;'])
    for name, size in theme["fontSizePx"].items():
        lines.append(f"  --mtl-size-{name}: {size}px;")
    for i, size in enumerate(theme["spacingPx"], 1):
        lines.append(f"  --mtl-space-{i}: {size}px;")
    return "\n".join(lines + ["}", ""])


def palette(data):
    color = data["theme"]["colors"]
    rows = [
        [("technologyRed", "Logo công nghệ"), ("technologyShadow", "Bóng logo"),
         ("retailRed", "Logo bán lẻ"), ("black", "Chữ logo")],
        [("primary", "Nút chính"), ("money", "Số tiền"),
         ("ink", "Chữ chính"), ("link", "Liên kết")],
    ]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 320" width="1000" height="320" role="img">',
           '<title>Màu logo và màu giao diện MTL</title>',
           f'<rect width="1000" height="320" rx="16" fill="{color["surface"]}"/>',
           f'<g font-family="Arial, sans-serif" fill="{color["ink"]}">']
    for j, row in enumerate(rows):
        for i, (key, label) in enumerate(row):
            x, y = 24 + i * 240, 20 + j * 150
            svg.extend([f'<g transform="translate({x},{y})">',
                        f'<rect width="232" height="72" rx="8" fill="{color[key]}"/>',
                        f'<text y="100" font-size="21" font-weight="700">{escape(label)}</text>',
                        f'<text y="126" font-size="19" font-family="monospace">{color[key]}</text>',
                        '</g>'])
    return "\n".join(svg + ["</g></svg>", ""])


def build(root=ROOT, write=False, production=False):
    data = read_json(root / "data/mtl.json")
    validate(data, root, production)
    outputs = {
        "dist/mtl.css": css(data["theme"]),
        "dist/mtl.js": "// Generated from data/mtl.json by scripts/build.py\n"
                       + "globalThis.MTL_PROFILE = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
        "docs/bang-mau.svg": palette(data),
    }
    for name, content in outputs.items():
        path = root / name
        if write:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
        elif not path.is_file() or path.read_bytes() != content.encode("utf-8"):
            raise ValueError(f"{name} chưa đồng bộ. Chạy python scripts/build.py --write")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="Ghi lại CSS, JavaScript và bảng màu.")
    mode.add_argument("--production", action="store_true", help="Yêu cầu hồ sơ đã duyệt.")
    args = parser.parse_args()
    try:
        data = build(write=args.write, production=args.production)
    except (ValueError, OSError) as error:
        print(f"Lỗi — {error}", file=sys.stderr)
        return 1
    print(f'MTL {data["version"]} ({data["status"]}) — Đã kiểm tra dữ liệu, logo, màu và tệp xuất.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
