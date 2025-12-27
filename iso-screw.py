#!/usr/bin/env python3
import inkex
from inkex import Group, Rectangle, Line, Path, PathElement

screws = {
# CHC- ISO 4762
"CHC" : {
    "M2":  {"dk": 3.8,  "Da": 2.6, "k": 2,  "s": 1.5, "t": 1,  "Lmin": 6,  "Lmax": 25, "Ltmin": 4,  "Ltmax": 20,  "p": 0.4},
    "M2.5":{"dk": 4.5,  "Da": 3.2, "k": 2.5,"s": 2,   "t": 1.2,"Lmin": 8,  "Lmax": 30, "Ltmin": 6,  "Ltmax": 25,  "p": 0.45},
    "M3":  {"dk": 5.5,  "Da": 3,   "k": 3,  "s": 2.5, "t": 1.3,"Lmin": 8,  "Lmax": 40, "Ltmin": 6,  "Ltmax": 35,  "p": 0.5},
    "M4":  {"dk": 7,    "Da": 4,   "k": 4,  "s": 3,   "t": 2,  "Lmin": 10, "Lmax": 50, "Ltmin": 8,  "Ltmax": 45,  "p": 0.7},
    "M5":  {"dk": 8.5,  "Da": 5,   "k": 5,  "s": 4,   "t": 2.5,"Lmin": 12, "Lmax": 60, "Ltmin": 10, "Ltmax": 55,  "p": 0.8},
    "M6":  {"dk": 10,   "Da": 6,   "k": 6,  "s": 5,   "t": 3,  "Lmin": 16, "Lmax": 80, "Ltmin": 14, "Ltmax": 70,  "p": 1},
    "M8":  {"dk": 13,   "Da": 8,   "k": 8,  "s": 6,   "t": 4,  "Lmin": 20, "Lmax": 100,"Ltmin": 16, "Ltmax": 85,  "p": 1.25},
    "M10": {"dk": 16,   "Da": 10,  "k": 10, "s": 8,   "t": 5,  "Lmin": 25, "Lmax": 120,"Ltmin": 20, "Ltmax": 100, "p": 1.5},
    "M12": {"dk": 18,   "Da": 12,  "k": 12, "s": 10,  "t": 6,  "Lmin": 30, "Lmax": 140,"Ltmin": 24, "Ltmax": 120, "p": 1.75},
    "M14": {"dk": 21,   "Da": 14,  "k": 14, "s": 12,  "t": 7,  "Lmin": 35, "Lmax": 160,"Ltmin": 28, "Ltmax": 140, "p": 2},
    "M16": {"dk": 24,   "Da": 16,  "k": 16, "s": 14,  "t": 8,  "Lmin": 40, "Lmax": 180,"Ltmin": 32, "Ltmax": 160, "p": 2},
    "M18": {"dk": 27,   "Da": 18,  "k": 18, "s": 15,  "t": 9,  "Lmin": 45, "Lmax": 200,"Ltmin": 36, "Ltmax": 180, "p": 2.5},
    "M20": {"dk": 30,   "Da": 20,  "k": 20, "s": 17,  "t": 10, "Lmin": 50, "Lmax": 220,"Ltmin": 40, "Ltmax": 200, "p": 2.5},
    "M22": {"dk": 33,   "Da": 22,  "k": 22, "s": 19,  "t": 11, "Lmin": 55, "Lmax": 240,"Ltmin": 44, "Ltmax": 220, "p": 2.5},
    "M24": {"dk": 36,   "Da": 24,  "k": 24, "s": 19,  "t": 12, "Lmin": 60, "Lmax": 260,"Ltmin": 48, "Ltmax": 240, "p": 3},
    "M27": {"dk": 41,   "Da": 27,  "k": 27, "s": 22,  "t": 13, "Lmin": 70, "Lmax": 300,"Ltmin": 56, "Ltmax": 280, "p": 3},
    "M30": {"dk": 46,   "Da": 30,  "k": 30, "s": 24,  "t": 14, "Lmin": 80, "Lmax": 330,"Ltmin": 64, "Ltmax": 300, "p": 3.5},
    "M33": {"dk": 50,   "Da": 33,  "k": 33, "s": 27,  "t": 15, "Lmin": 90, "Lmax": 360,"Ltmin": 72, "Ltmax": 330, "p": 3.5},
    "M36": {"dk": 55,   "Da": 36,  "k": 36, "s": 30,  "t": 16, "Lmin": 100,"Lmax": 400,"Ltmin": 80, "Ltmax": 360, "p": 4},
    "M39": {"dk": 60,   "Da": 39,  "k": 39, "s": 32,  "t": 17, "Lmin": 110,"Lmax": 440,"Ltmin": 88, "Ltmax": 400, "p": 4},
    "M42": {"dk": 65,   "Da": 42,  "k": 42, "s": 34,  "t": 18, "Lmin": 120,"Lmax": 480,"Ltmin": 96, "Ltmax": 440, "p": 4.5},
},

# H - ISO 4014
"H" : {
    "M2":  {"s": 4,   "e": 4.62, "k": 1.4, "Da": 2,  "Lmin": 6,  "Lmax": 40,  "Ltmin": 4,  "Ltmax": 20,  "p": 0.4},
    "M2.5":{"s": 5,   "e": 5.77, "k": 1.7, "Da": 2.5,"Lmin": 8,  "Lmax": 50,  "Ltmin": 6,  "Ltmax": 25,  "p": 0.45},
    "M3":  {"s": 5.5, "e": 6.35, "k": 2,   "Da": 3,  "Lmin": 8,  "Lmax": 60,  "Ltmin": 6,  "Ltmax": 30,  "p": 0.5},
    "M4":  {"s": 7,   "e": 8.08, "k": 2.8, "Da": 4,  "Lmin": 10, "Lmax": 70,  "Ltmin": 8,  "Ltmax": 35,  "p": 0.7},
    "M5":  {"s": 8,   "e": 9.24, "k": 3.5, "Da": 5,  "Lmin": 12, "Lmax": 80,  "Ltmin": 10, "Ltmax": 40,  "p": 0.8},
    "M6":  {"s": 10,  "e": 11.55,"k": 4,   "Da": 6,  "Lmin": 16, "Lmax": 100, "Ltmin": 14, "Ltmax": 50,  "p": 1},
    "M8":  {"s": 13,  "e": 15.01,"k": 5.3, "Da": 8,  "Lmin": 20, "Lmax": 130, "Ltmin": 16, "Ltmax": 60,  "p": 1.25},
    "M10": {"s": 17,  "e": 19.63,"k": 6.4, "Da": 10, "Lmin": 25, "Lmax": 160, "Ltmin": 20, "Ltmax": 70,  "p": 1.5},
    "M12": {"s": 19,  "e": 21.94,"k": 7.5, "Da": 12, "Lmin": 30, "Lmax": 200, "Ltmin": 24, "Ltmax": 80,  "p": 1.75},
    "M14": {"s": 22,  "e": 25.40,"k": 8.8, "Da": 14, "Lmin": 35, "Lmax": 240, "Ltmin": 28, "Ltmax": 90,  "p": 2},
    "M16": {"s": 24,  "e": 27.71,"k": 10,  "Da": 16, "Lmin": 40, "Lmax": 260, "Ltmin": 32, "Ltmax": 100, "p": 2},
    "M18": {"s": 27,  "e": 31.18,"k": 11.5,"Da": 18, "Lmin": 45, "Lmax": 280, "Ltmin": 36, "Ltmax": 110, "p": 2.5},
    "M20": {"s": 30,  "e": 34.64,"k": 12.5,"Da": 20, "Lmin": 50, "Lmax": 300, "Ltmin": 40, "Ltmax": 120, "p": 2.5},
    "M22": {"s": 32,  "e": 36.95,"k": 14,  "Da": 22, "Lmin": 55, "Lmax": 320, "Ltmin": 44, "Ltmax": 130, "p": 2.5},
    "M24": {"s": 36,  "e": 41.57,"k": 15,  "Da": 24, "Lmin": 60, "Lmax": 360, "Ltmin": 48, "Ltmax": 140, "p": 3},
    "M27": {"s": 41,  "e": 47.32,"k": 17,  "Da": 27, "Lmin": 70, "Lmax": 400, "Ltmin": 56, "Ltmax": 160, "p": 3},
    "M30": {"s": 46,  "e": 53.05,"k": 18.7,"Da": 30, "Lmin": 80, "Lmax": 450, "Ltmin": 64, "Ltmax": 180, "p": 3.5},
    "M33": {"s": 50,  "e": 57.74,"k": 21,  "Da": 33, "Lmin": 90, "Lmax": 500, "Ltmin": 72, "Ltmax": 200, "p": 3.5},
    "M36": {"s": 55,  "e": 63.51,"k": 22.5,"Da": 36, "Lmin": 100,"Lmax": 550, "Ltmin": 80, "Ltmax": 220, "p": 4},
    "M39": {"s": 60,  "e": 69.28,"k": 25,  "Da": 39, "Lmin": 110,"Lmax": 600, "Ltmin": 88, "Ltmax": 240, "p": 4},
    "M42": {"s": 65,  "e": 75.06,"k": 26,  "Da": 42, "Lmin": 120,"Lmax": 650, "Ltmin": 96, "Ltmax": 260, "p": 4.5},
}
}

#TODO : suppress this conversion factor 
fact = 0.264583  # for thickness only

class IsoScrew(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--thick_line", type=float, default=0.5)
        pars.add_argument("--thin_line", type=float, default=0.25)
        pars.add_argument("--dashed_length", type=int, default=4)
        pars.add_argument("--mixed_long_length", type=int, default=20)
        pars.add_argument("--color", type=int, default=255)
        pars.add_argument("--screw_type", default="CHC")
        pars.add_argument("--diameter", default="M6")
        pars.add_argument("--screw_length", type=int, default=30)
        pars.add_argument("--thread_length", type=int, default=22)
        pars.add_argument("--draw_axis", default="true")
        pars.add_argument("--draw_recess", default="true")
        pars.add_argument("--show_thread", default="true")
        pars.add_argument("--general_parameters", type=str, help="JSON string of general parameters")
        pars.add_argument("--screw_parameters", type=str, help="JSON string of screw parameters")

    def effect(self):
        color = self.convertIntColor2Hex(self.options.color)
        type = self.options.screw_type
        dim = self.options.diameter
        d = screws[type][dim]
        L = self.options.screw_length
        Lt = self.options.thread_length

        Da, k, s, p = d["Da"], d["k"], d["s"], d["p"]

        # get specific dimensions according to screw type...
        if type == "H":
            e = d["e"]
        elif type == "CHC":
            dk, t = d["dk"], d["t"]

        # verification of screw conformity
        Lmin, Lmax, Ltmin, Ltmax = d["Lmin"], d["Lmax"], d["Ltmin"], d["Ltmax"]
        warnings = []
        # clamp L to [Lmin, Lmax]
        if L < Lmin:
            warnings.append(f"Screw length forbidden ({L} mm) -> clamped to {Lmin} mm")
            L = Lmin
        elif L > Lmax:
            warnings.append(f"Screw length forbidden ({L} mm) -> clamped to {Lmax} mm")
            L = Lmax

        # clamp Lt to [Ltmin, Ltmax]
        if Lt < Ltmin:
            warnings.append(f"Screw thread forbidden ({Lt} mm) -> clamped to {Ltmin} mm")
            Lt = Ltmin
        elif Lt > Ltmax:
            warnings.append(f"Screw thread forbidden ({Lt} mm) -> clamped to {Ltmax} mm")
            Lt = Ltmax

        # ensure Lt <= L - 3*p
        max_Lt = L - 3 * p
        if Lt > max_Lt:
            warnings.append(f"Screw thread ({Lt} mm) exceeds current screw capacity -> clamped to {max_Lt} mm")
            Lt = max_Lt

        # give feedback
        for w in warnings:
            inkex.errormsg(f"[WARNING] Screw {dim}: {w}")
        if warnings:
            inkex.errormsg(f"Final dimensions: L = {L} mm, Lt = {Lt} mm") 

        def str2bool(val):
            if val is None:
                return False
            return str(val).lower() in ("1", "true", "yes") 

        draw_axis = str2bool(self.options.draw_axis)
        draw_recess = str2bool(self.options.draw_recess)
        show_thread = str2bool(self.options.show_thread)

        # lines styles
        thick = self.options.thick_line*fact
        thin = self.options.thin_line*fact
        dashed_length = self.options.dashed_length*fact
        mixed_length = self.options.mixed_long_length*fact
        off_th = 1.885*(thick - thin)  # to align "same lines" with different thicknesses
        sthick = f"{thick}mm"
        sthin = f"{thin}mm"
        thick_line = f"stroke:{color};stroke-width:{sthick};fill:white;stroke-linecap:round;"
        thick_line_flat = f"stroke:{color};stroke-width:{sthick};fill:white;"
        thin_line = f"stroke:{color};stroke-width:{sthin};fill:none;"
        thin_line_flat = f"stroke:{color};stroke-width:{sthin};fill:none;"
        dashed_line = f"stroke:{color};stroke-width:{sthin};stroke-dasharray:{dashed_length},{dashed_length/2};fill:none;stroke-linecap:round;"
        mixed = f"{mixed_length},{mixed_length/6},{mixed_length/6},{mixed_length/6}"
        mixed_line = f"stroke:{color};stroke-width:{sthin};stroke-dasharray:{mixed};fill:none;stroke-linecap:round;"

        # layer and group
        layer = self.svg.get_current_layer()
        g = Group(label=f"Vis CHC {dim}")
        layer.add(g)

        # reference position (point of intersection of the screw axis and the head/body separation plane)
        #TODO: to modify ?
        x0, y0 = 0, 0

        diff = 1.2268 * p  # for 45-degree chamfers

        # screw head
        if type == "H":
            tete = inkex.PathElement()
            tete.set("d",
                f"M {x0 - 1.12*k},{y0 + e/2}"
                f"L {x0 - 0.15*k},{y0 + e/2}"
                f"L {x0 - 0.15*k},{y0 - e/2}"
                f"L {x0 - 1.12*k},{y0 - e/2}"
                f"M {x0 - 1.35*k},{y0 + (e+Da)/4}" f"L {x0 - 1.35*k},{y0 - (e+Da)/4}"
                f"M {x0 - 0.15*k},{y0 + 0.87*e/2}" f"L {x0},{y0 + 0.87*e/2 - 0.15*k}"
                f"L {x0},{y0 - 0.87*e/2 + 0.15*k}" f"L {x0 - 0.15*k},{y0 - 0.87*e/2}"
                f"M {x0 - 1.12*k},{y0 + Da/2}" f"L {x0 - 0.15*k},{y0 + Da/2}"
                f"M {x0 - 1.12*k},{y0 - Da/2}" f"L {x0 - 0.15*k},{y0 - Da/2}"
                # sup. arc
                f"M {x0 - 1.12*k}, {y0 + e/2}"
                f"C {x0 - 1.427*k},{y0 + e/2 - (e - Da)/7} {x0 - 1.427*k},{y0 + Da/2 + (e - Da)/7} {x0 - 1.12*k},{y0 + Da/2}"
                # inf. arc
                f"M {x0 - 1.12*k}, {y0 - e/2}"
                f"C {x0 - 1.427*k},{y0 - e/2 + (e - Da)/7} {x0 - 1.427*k},{y0 - Da/2 - (e - Da)/7} {x0 - 1.12*k},{y0 - Da/2}"
                # center arc
                f"M {x0 - 1.12*k}, {y0 + Da/2}"
                f"C {x0 - 1.427*k},{y0 + (Da)/3.5} {x0 - 1.427*k},{y0 - Da/3.5} {x0 - 1.12*k},{y0 - Da/2}")
            tete.style = thick_line
            g.add(tete)
        elif type == "CHC":
            head = inkex.PathElement()
            head.set("d",
                f"M {x0 - k},{y0}"
                f"L {x0 - k},{y0 + dk/2}"
                f"L {x0},{y0 + dk/2}"
                f"L {x0},{y0 - dk/2}"
                f"L {x0 - k},{y0 - dk/2}"
                f"L {x0 - k},{y0}")
            head.style = thick_line
            g.add(head)

            # recess
            if draw_recess:
                h1 = 0.577 * s   # intermediate intersections
                h2 = 0.288 * s   # horizontal faces
                xL = x0 - k
                xR = x0 - k + t
                xC = x0 - k + t + h1/2
                d = (f"M {xL},{y0 + h1}" f"L {xR},{y0 + h1}" f"L {xC},{y0}"
                    f"M {xL},{y0 - h1}" f"L {xR},{y0 - h1}" f"L {xC},{y0}"
                    f"M {xR},{y0 + h1}" f"L {xR},{y0 - h1}"
                    f"M {xL},{y0 + h2}" f"L {xR},{y0 + h2}"
                    f"M {xL},{y0 - h2}" f"L {xR},{y0 - h2}")
                recess = inkex.PathElement()
                recess.set("d", d)
                recess.style = dashed_line
                g.add(recess)
        
        off = float(thick) # management of dividing lines

        # screw body (and its chamfer)
        body = inkex.PathElement()
        body.set("d",
            f"M {x0},{y0 + Da/2}"
            f"L {x0 + L},{y0 + Da/2}"
            f"L {x0 + L + diff/2},{y0 + Da/2 - diff/2}"
            f"L {x0 + L + diff/2},{y0 - Da/2 + diff/2}"
            f"L {x0 + L},{y0 - Da/2}"
            f"L {x0},{y0 - Da/2}"
            f"L {x0},{y0 + Da/2}")
        body.style = thick_line
        g.add(body)
        thread_sep = inkex.PathElement()
        thread_sep.set("d",
            f"M {x0 + L - Lt + off},{y0 + Da/2}"
            f"L {x0 + L - Lt + off},{y0 - Da/2}")
        thread_sep.style = thick_line
        g.add(thread_sep)
        chamfer_sep = inkex.PathElement()
        chamfer_sep.set("d",
            f"M {x0 + L - off},{y0 + Da/2}"
            f"L {x0 + L - off},{y0 - Da/2}")
        chamfer_sep.style = thick_line
        g.add(chamfer_sep)

        # screw_thread
        Df = Da - diff - 2*off_th
        screw_thread = inkex.PathElement()
        screw_thread.set("d",
            f"M {x0 + L - Lt - diff},{y0 + Da/2}"
            f"L {x0 + L - Lt},{y0 + Df/2 - off_th}"
            f"L {x0 + L + diff/2},{y0 + Df/2 - off_th}"
            f"M {x0 + L - Lt - diff},{y0 - Da/2}"
            f"L {x0 + L - Lt},{y0 - Df/2 + off_th}"
            f"L {x0 + L + diff/2},{y0 - Df/2 + off_th}")
        screw_thread.style = thin_line
        g.add(screw_thread)

        # show internal thread
        if show_thread:
            drilling = inkex.PathElement()
            drilling.set("d",
                f"M {x0 + L + diff/2},{y0 + Df / 2}"
                f"L {x0 + L + diff/2 + 7 * p},{y0 + Df / 2}"
                f"L {x0 + L + diff/2 + 7 * p + Df / 4},{y0}"
                f"L {x0 + L + diff/2 + 7 * p},{y0 - Df / 2}"
                f"L {x0 + L + diff/2},{y0 - Df / 2}"
                f"M {x0 + L + diff/2 + 3.5 * p},{y0 + Da / 2 + 2*off_th}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 - Da / 2 - 2*off_th}"
                f"M {x0 + L + diff/2 + 7 * p - off},{y0 + Df / 2}" f"L {x0 + L + diff/2 + 7 * p - off},{y0 - Df / 2}")
            drilling.style = thick_line_flat
            g.add(drilling)

            internal_thread = inkex.PathElement()
            internal_thread.set("d",
                f"M {x0 + L},{y0 + Da / 2 + off_th}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 + Da / 2 + off_th}"
                f"M {x0 + L},{y0 - Da / 2 - off_th}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 - Da / 2 - off_th}"
                )
            internal_thread.style = thin_line_flat
            g.add(internal_thread)
        
        # draw axis
        if draw_axis:
            if show_thread:
                min_axis_length = L + k + 7*p + Da/2 + 40*fact
                center = (L + 7*p + Da/2 - k) / 2
            else:
                min_axis_length = L + k + 40*fact
                center = (L - k) / 2
            axis_length = mixed_length
            while axis_length < min_axis_length :
                axis_length += 1.5 * mixed_length
            axe = inkex.PathElement()
            axe.set("d",
                f"M {x0 + center - axis_length / 2},{y0}" f"L {x0 + center + axis_length / 2},{y0}"
                )
            axe.style = mixed_line
            g.add(axe)

        #self.msg(f"Screw drawn !")

    def convertIntColor2Hex(self, i):
            return "#"+("00000000"+hex(int(i))[2:])[-8:-2]


if __name__ == "__main__":
    IsoScrew().run()
