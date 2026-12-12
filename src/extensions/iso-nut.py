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

# (d_nominal, pitch, s_across_flats, m_h, m_hm, d_km, m_km, t_mb)
NUTS = {
    "M3":  (3.0,  0.50, 5.5,  2.4, 1.6, 8.0,  3.5, 1.0),
    "M4":  (4.0,  0.70, 7.0,  3.2, 2.0, 10.0, 4.0, 1.0),
    "M5":  (5.0,  0.80, 8.0,  4.0, 2.4, 13.0, 4.0, 1.0),
    "M6":  (6.0,  1.00, 10.0, 5.0, 3.2, 15.0, 4.0, 1.0),
    "M8":  (8.0,  1.25, 13.0, 6.5, 4.0, 18.0, 5.0, 1.0),
    "M10": (10.0, 1.50, 16.0, 8.0, 5.0, 20.0, 5.0, 1.0),
    "M12": (12.0, 1.75, 18.0, 10.8, 6.0, 22.0, 6.0, 1.0),
    "M16": (16.0, 2.00, 24.0, 14.8, 8.0, 28.0, 7.0, 1.25),
    "M20": (20.0, 2.50, 30.0, 18.0, 10.0, 34.0, 8.0, 1.25),
}

NUT_LABEL_KEYS = {
    "h": "nut_h",
    "hm": "nut_hm",
    "km_mb": "nut_km_mb",
}


class IsoNut(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--nut_type", default="h")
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

    def _minor_diameter(self, d_nom, pitch):
        # Thread minor diameter approximation (ISO metric internal thread)
        return max(0.5, d_nom - 1.0825 * pitch)

    def _draw_hex_nut(self, bg, fg, d_nom, pitch, s_val, height, styles):
        d_minor = self._minor_diameter(d_nom, pitch)
        r_minor = d_minor / 2.0
        r_outer = (s_val * 1.1547) / 2.0
        chamfer = min(height * 0.15, (r_outer - r_minor) * 0.35)

        y_top_ext = -r_outer
        y_top_int = -r_minor
        y_bot_int = r_minor
        y_bot_ext = r_outer

        if bg is not None:
            d_bg = (
                f"M 0,{y_top_int} L {height},{y_top_int} L {height},{y_top_ext + chamfer} "
                f"L {height - chamfer},{y_top_ext} L {chamfer},{y_top_ext} L 0,{y_top_ext + chamfer} Z "
                f"M 0,{y_bot_int} L {height},{y_bot_int} L {height},{y_bot_ext - chamfer} "
                f"L {height - chamfer},{y_bot_ext} L {chamfer},{y_bot_ext} L 0,{y_bot_ext - chamfer} Z"
            )
            add_path(bg, d_bg, styles["mask"])

        # Top section half
        d_top = (
            f"M 0,{y_top_int} L {height},{y_top_int} L {height},{y_top_ext + chamfer} "
            f"L {height - chamfer},{y_top_ext} L {chamfer},{y_top_ext} L 0,{y_top_ext + chamfer} Z"
        )
        add_path(fg, d_top, styles["thick_line"])

        # Bottom section half
        d_bot = (
            f"M 0,{y_bot_int} L {height},{y_bot_int} L {height},{y_bot_ext - chamfer} "
            f"L {height - chamfer},{y_bot_ext} L {chamfer},{y_bot_ext} L 0,{y_bot_ext - chamfer} Z"
        )
        add_path(fg, d_bot, styles["thick_line"])

        # Chamfer & thread lines
        add_path(fg, f"M {chamfer},{y_top_ext} L {chamfer},{y_top_int}", styles["thin_line"])
        add_path(fg, f"M {height - chamfer},{y_top_ext} L {height - chamfer},{y_top_int}", styles["thin_line"])
        add_path(fg, f"M {chamfer},{y_bot_ext} L {chamfer},{y_bot_int}", styles["thin_line"])
        add_path(fg, f"M {height - chamfer},{y_bot_ext} L {height - chamfer},{y_bot_int}", styles["thin_line"])

        r_maj = d_nom / 2.0
        add_path(fg, f"M 0,{-r_maj} L {height},{-r_maj}", styles["thin_line"])
        add_path(fg, f"M 0,{r_maj} L {height},{r_maj}", styles["thin_line"])

        return height

    def _draw_km_with_mb(self, bg, fg, d_nom, pitch, d_km, m_km, t_mb, styles):
        d_minor = self._minor_diameter(d_nom, pitch)
        r_minor = d_minor / 2.0
        r_maj = d_nom / 2.0
        r_km = d_km / 2.0

        # 1. MB lock washer (x from 0 to t_mb)
        x_mb_end = t_mb
        slot_depth = min(t_mb * 0.5, (r_km - r_minor) * 0.3)

        if bg is not None:
            d_bg_mb = (
                f"M 0,{-r_minor} L {x_mb_end},{-r_minor} L {x_mb_end},{-r_km} L 0,{-r_km} Z "
                f"M 0,{r_minor} L {x_mb_end},{r_minor} L {x_mb_end},{r_km} L 0,{r_km} Z"
            )
            add_path(bg, d_bg_mb, styles["mask"])

        add_path(
            fg,
            f"M 0,{-r_minor} L {x_mb_end},{-r_minor} L {x_mb_end},{-r_km} L 0,{-r_km} Z",
            styles["thick_line"],
        )
        add_path(
            fg,
            f"M 0,{r_minor} L {x_mb_end},{r_minor} L {x_mb_end},{r_km} L 0,{r_km} Z",
            styles["thick_line"],
        )
        # Locking tab marker on MB washer
        add_path(
            fg,
            f"M {x_mb_end - slot_depth},{-r_minor} L {x_mb_end - slot_depth},{-r_maj}",
            styles["thin_line"],
        )
        add_path(
            fg,
            f"M {x_mb_end - slot_depth},{r_minor} L {x_mb_end - slot_depth},{r_maj}",
            styles["thin_line"],
        )

        # 2. KM slotted nut (x from x_mb_end to x_mb_end + m_km)
        x_km_start = x_mb_end
        x_km_end = x_km_start + m_km
        notch_w = max(0.8, pitch * 1.2)
        notch_h = max(0.8, (r_km - r_minor) * 0.25)

        if bg is not None:
            d_bg_km = (
                f"M {x_km_start},{-r_minor} L {x_km_end},{-r_minor} L {x_km_end},{-r_km} "
                f"L {x_km_start},{-r_km} Z "
                f"M {x_km_start},{r_minor} L {x_km_end},{r_minor} L {x_km_end},{r_km} "
                f"L {x_km_start},{r_km} Z"
            )
            add_path(bg, d_bg_km, styles["mask"])

        add_path(
            fg,
            f"M {x_km_start},{-r_minor} L {x_km_end},{-r_minor} L {x_km_end},{-r_km} L {x_km_start},{-r_km} Z",
            styles["thick_line"],
        )
        add_path(
            fg,
            f"M {x_km_start},{r_minor} L {x_km_end},{r_minor} L {x_km_end},{r_km} L {x_km_start},{r_km} Z",
            styles["thick_line"],
        )

        # Outer notches on KM nut
        add_path(
            fg,
            f"M {x_km_end - notch_w},{-r_km} L {x_km_end - notch_w},{-r_km + notch_h} "
            f"L {x_km_end},{-r_km + notch_h}",
            styles["thin_line"],
        )
        add_path(
            fg,
            f"M {x_km_end - notch_w},{r_km} L {x_km_end - notch_w},{r_km - notch_h} "
            f"L {x_km_end},{r_km - notch_h}",
            styles["thin_line"],
        )

        # Thread crest lines
        add_path(fg, f"M {x_km_start},{-r_maj} L {x_km_end},{-r_maj}", styles["thin_line"])
        add_path(fg, f"M {x_km_start},{r_maj} L {x_km_end},{r_maj}", styles["thin_line"])

        return x_km_end

    def effect(self):
        n_type = self.options.nut_type
        dim = self.options.diameter
        lang = self.options.lang

        d_nom, pitch, s_val, m_h, m_hm, d_km, m_km, t_mb = NUTS[dim]

        draw_axis = parse_bool(self.options.draw_axis)
        mask_bg = parse_bool(self.options.mask_background)
        color = parse_color(self.options.color)

        styles = build_styles(
            color=color,
            thick_mm=self.options.thick_line,
            thin_mm=self.options.thin_line,
            mixed_mm=self.options.mixed_long_length,
        )

        label_key = NUT_LABEL_KEYS.get(n_type, "nut_h")
        nut_label = tr(label_key, lang=lang)

        layer = self.svg.get_current_layer()
        root = create_positioned_group(
            layer,
            label=f"{nut_label} {dim}",
            x0_mm=self.options.x0,
            y0_mm=self.options.y0,
            angle_deg=self.options.angle,
            scale=self.options.global_scale,
        )

        bg = Group(label="Background mask") if mask_bg else None
        if bg is not None:
            root.add(bg)

        fg = Group(label="Geometry")
        root.add(fg)

        if n_type == "h":
            total_len = self._draw_hex_nut(bg, fg, d_nom, pitch, s_val, m_h, styles)
        elif n_type == "hm":
            total_len = self._draw_hex_nut(bg, fg, d_nom, pitch, s_val, m_hm, styles)
        else:
            total_len = self._draw_km_with_mb(bg, fg, d_nom, pitch, d_km, m_km, t_mb, styles)

        if draw_axis:
            margin = 8.0 * (1.0 / MM_TO_PX)
            half_len = max(styles["mixed_len"] / 2.0, total_len / 2.0 + margin)
            x_mid = total_len / 2.0
            add_path(
                fg,
                f"M {x_mid - half_len},0 L {x_mid + half_len},0",
                styles["mixed_line"],
            )


if __name__ == "__main__":
    IsoNut().run()