#!/usr/bin/env python3
import inkex
from inkex import Group, PathElement

MM_TO_PX = 96.0 / 25.4

TRANSLATIONS = {
    "en": {
        "clamp_l_min": "L ({L} mm) < Lmin ({Lmin} mm) -> clamped to {val} mm",
        "clamp_l_max": "L ({L} mm) > Lmax ({Lmax} mm) -> clamped to {val} mm",
        "warn_l_range": "L ({L} mm) outside ISO range [{Lmin}..{Lmax}] mm -> kept as requested",
        "washer_normal": "Flat normal washer",
        "washer_large": "Flat large washer",
        "washer_narrow": "Flat narrow washer",
        "washer_grower": "Spring lock washer (Grower)",
        "nut_h": "Hex nut H",
        "nut_hm": "Thin hex nut HM",
        "nut_km_mb": "Slotted nut KM + MB lock washer",
    },
    "fr": {
        "clamp_l_min": "L ({L} mm) < Lmin ({Lmin} mm) -> ramené à {val} mm",
        "clamp_l_max": "L ({L} mm) > Lmax ({Lmax} mm) -> ramené à {val} mm",
        "warn_l_range": "L ({L} mm) hors plage ISO [{Lmin}..{Lmax}] mm -> conservé à la demande",
        "washer_normal": "Rondelle plate normale",
        "washer_large": "Rondelle plate large",
        "washer_narrow": "Rondelle plate étroite",
        "washer_grower": "Rondelle Grower",
        "nut_h": "Écrou hexagonal H",
        "nut_hm": "Écrou hexagonal bas HM",
        "nut_km_mb": "Écrou à encoches KM + rondelle MB",
    },
}


def tr(key, lang="en", **kwargs):
    locale = TRANSLATIONS.get(lang) or TRANSLATIONS["en"]
    template = locale.get(key) or TRANSLATIONS["en"].get(key, key)
    return template.format(**kwargs)


def parse_bool(val):
    if isinstance(val, bool):
        return val
    return str(val or "").strip().lower() in ("1", "true", "yes", "on")


def parse_color(raw_color):
    if isinstance(raw_color, inkex.Color):
        return str(raw_color)
    try:
        val = int(raw_color)
        rgba = val & 0xFFFFFFFF
        rgb = (rgba >> 8) & 0xFFFFFF
        return f"#{rgb:06x}"
    except (ValueError, TypeError):
        return str(raw_color) if raw_color else "#000000"


def build_styles(color, thick_mm=0.50, thin_mm=0.25, dashed_mm=4.0, mixed_mm=20.0):
    thick = thick_mm * MM_TO_PX
    thin = thin_mm * MM_TO_PX
    dashed_len = dashed_mm * MM_TO_PX
    mixed_len = mixed_mm * MM_TO_PX

    return {
        "thick": thick,
        "thin": thin,
        "dashed_len": dashed_len,
        "mixed_len": mixed_len,
        "thick_line": f"stroke:{color};stroke-width:{thick}px;fill:none;stroke-linecap:round;",
        "thick_line_flat": f"stroke:{color};stroke-width:{thick}px;fill:none;",
        "thin_line": f"stroke:{color};stroke-width:{thin}px;fill:none;",
        "dashed_line": (
            f"stroke:{color};stroke-width:{thin}px;"
            f"stroke-dasharray:{dashed_len},{dashed_len / 2.0};fill:none;stroke-linecap:round;"
        ),
        "mixed_line": (
            f"stroke:{color};stroke-width:{thin}px;"
            f"stroke-dasharray:{mixed_len},{mixed_len / 6.0},{mixed_len / 6.0},{mixed_len / 6.0};"
            f"fill:none;stroke-linecap:round;"
        ),
        "mask": "fill:#ffffff;fill-opacity:1;stroke:none;",
    }


def add_path(group, d, style):
    el = PathElement()
    el.set("d", d)
    el.style = style
    group.add(el)
    return el


def create_positioned_group(layer, label, x0_mm=0.0, y0_mm=0.0, angle_deg=0.0, scale=1.0):
    safe_scale = scale if scale > 0 else 1.0
    x0_px = x0_mm * MM_TO_PX
    y0_px = y0_mm * MM_TO_PX
    suffix = f" [x{safe_scale:.2f}]" if abs(safe_scale - 1.0) > 1e-6 else ""
    group = Group(label=f"{label}{suffix}")
    layer.add(group)

    transforms = []
    if abs(x0_px) > 1e-9 or abs(y0_px) > 1e-9:
        transforms.append(f"translate({x0_px},{y0_px})")
    if abs(angle_deg) > 1e-9:
        transforms.append(f"rotate({angle_deg})")
    if abs(safe_scale - 1.0) > 1e-9:
        transforms.append(f"scale({safe_scale})")

    if transforms:
        group.set("transform", " ".join(transforms))

    return group


def warn_user(prefix, message):
    inkex.errormsg(f"[{prefix}] {message}")