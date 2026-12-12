#!/usr/bin/env python3
import inkex
from inkex import Group

from iso_common import (
    MM_TO_PX,
    add_path,
    build_styles,
    create_positioned_group,
    parse_bool,
    parse_color,
    tr,
)

WASHERS = {
    "M3":  {"d": 3.2,  "normal": (7.0, 0.5),  "large": (9.0, 0.8),  "narrow": (6.0, 0.5),  "grower": (6.2, 0.8)},
    "M4":  {"d": 4.3,  "normal": (9.0, 0.8),  "large": (12.0, 1.0), "narrow": (8.0, 0.5),  "grower": (7.6, 0.9)},
    "M5":  {"d": 5.3,  "normal": (10.0, 1.0), "large": (15.0, 1.2), "narrow": (9.0, 1.0),  "grower": (9.2, 1.2)},
    "M6":  {"d": 6.4,  "normal": (12.0, 1.6), "large": (18.0, 1.5), "narrow": (11.0, 1.6), "grower": (11.8, 1.6)},
    "M8":  {"d": 8.4,  "normal": (16.0, 1.6), "large": (24.0, 2.0), "narrow": (15.0, 1.6), "grower": (14.8, 2.0)},
    "M10": {"d": 10.5, "normal": (20.0, 2.0), "large": (30.0, 2.5), "narrow": (18.0, 2.0), "grower": (18.1, 2.2)},
    "M12": {"d": 13.0, "normal": (24.0, 2.5), "large": (36.0, 3.0), "narrow": (20.0, 2.5), "grower": (21.1, 2.5)},
    "M16": {"d": 17.0, "normal": (30.0, 3.0), "large": (48.0, 4.0), "narrow": (28.0, 3.0), "grower": (27.4, 3.5)},
    "M20": {"d": 21.0, "normal": (37.0, 3.0), "large": (60.0, 4.0), "narrow": (34.0, 3.0), "grower": (33.6, 4.0)},
}

WASHER_LABEL_KEYS = {
    "normal": "washer_normal",
    "large": "washer_large",
    "narrow": "washer_narrow",
    "grower": "washer_grower",
}


class IsoWasher(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--washer_type", default="normal")
        pars.add_argument("--diameter", default="M6")
        pars.add_argument("--draw_axis", default="true")
        pars.add_argument("--mask_background", default="true")
        pars.add_argument("--lang", default="en")
        pars.add_argument("--thick_line", type=float, default=0.50)
        pars.add_argument("--thin_line", type=float, default=0.25)
        pars.add_argument("--mixed_long_length", type=int, default=20)
        pars.add_argument("--color", default="255")
        pars.add_argument("--x0", type=float, default=0.0)
        pars.add_argument("--y0", type=float, default=0.0)
        pars.add_argument("--angle", type=float, default=0.0)
        pars.add_argument("--global_scale", type=float, default=1.0)

    def _draw_section_rect(self, group, x_left, width, y_top, y_bot, style):
        x_right = x_left + width
        d = (
            f"M {x_left},{y_top} L {x_right},{y_top} L {x_right},{y_bot} "
            f"L {x_left},{y_bot} Z"
        )
        add_path(group, d, style)

    def effect(self):
        w_type = self.options.washer_type
        dim = self.options.diameter
        lang = self.options.lang
        spec = WASHERS[dim]
        d_int = spec["d"]
        d_ext, thick_mm = spec.get(w_type, spec["normal"])

        draw_axis = parse_bool(self.options.draw_axis)
        mask_bg = parse_bool(self.options.mask_background)
        color = parse_color(self.options.color)

        styles = build_styles(
            color=color,
            thick_mm=self.options.thick_line,
            thin_mm=self.options.thin_line,
            mixed_mm=self.options.mixed_long_length,
        )

        w_label = tr(WASHER_LABEL_KEYS.get(w_type, "washer_normal"), lang=lang)
        layer = self.svg.get_current_layer()
        root = create_positioned_group(
            layer,
            label=f"{w_label} {dim}",
            x0_mm=self.options.x0,
            y0_mm=self.options.y0,
            angle_deg=self.options.angle,
            scale=self.options.global_scale,
        )

        y_top_inner = -d_int / 2.0
        y_bot_inner = d_int / 2.0
        y_top_outer = -d_ext / 2.0
        y_bot_outer = d_ext / 2.0

        if mask_bg:
            bg = Group(label="Background mask")
            root.add(bg)
            self._draw_section_rect(bg, 0.0, thick_mm, y_top_outer, y_top_inner, styles["mask"])
            self._draw_section_rect(bg, 0.0, thick_mm, y_bot_inner, y_bot_outer, styles["mask"])

        fg = Group(label="Geometry")
        root.add(fg)

        self._draw_section_rect(fg, 0.0, thick_mm, y_top_outer, y_top_inner, styles["thick_line"])
        self._draw_section_rect(fg, 0.0, thick_mm, y_bot_inner, y_bot_outer, styles["thick_line"])

        if w_type == "grower":
            step = thick_mm * 0.35
            d_slot = (
                f"M 0,{y_top_outer} L {step},{y_top_outer + step} "
                f"M 0,{y_bot_outer} L {step},{y_bot_outer - step}"
            )
            add_path(fg, d_slot, styles["thin_line"])

        if draw_axis:
            margin = 8.0 * (1.0 / MM_TO_PX)
            half_len = max(styles["mixed_len"] / 2.0, thick_mm / 2.0 + margin)
            x_mid = thick_mm / 2.0
            add_path(
                fg,
                f"M {x_mid - half_len},0 L {x_mid + half_len},0",
                styles["mixed_line"],
            )


if __name__ == "__main__":
    IsoWasher().run()