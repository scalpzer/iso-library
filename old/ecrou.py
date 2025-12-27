#!/usr/bin/env python3
import inkex
from inkex import Group, Rectangle, Line, Path, PathElement

# Ecrou hexagonal - ISO 4032 (standard) + ISO 4035 (mince)
# m  = hauteur écrou standard
# mm = hauteur écrou mince

ECROU_H = {
    "M2":  {"s": 4,   "e": 4.62, "m": 1.6,  "mm": 1.2,  "Da": 2,  "p": 0.4},
    "M2.5":{"s": 5,   "e": 5.77, "m": 2.0,  "mm": 1.6,  "Da": 2.5,"p": 0.45},
    "M3":  {"s": 5.5, "e": 6.35, "m": 2.4,  "mm": 1.8,  "Da": 3,  "p": 0.5},
    "M4":  {"s": 7,   "e": 8.08, "m": 3.2,  "mm": 2.2,  "Da": 4,  "p": 0.7},
    "M5":  {"s": 8,   "e": 9.24, "m": 4.0,  "mm": 2.7,  "Da": 5,  "p": 0.8},
    "M6":  {"s": 10,  "e": 11.55,"m": 5.0,  "mm": 3.0,  "Da": 6,  "p": 1.0},
    "M8":  {"s": 13,  "e": 15.01,"m": 6.5,  "mm": 4.0,  "Da": 8,  "p": 1.25},
    "M10": {"s": 17,  "e": 19.63,"m": 8.0,  "mm": 5.0,  "Da": 10, "p": 1.5},
    "M12": {"s": 19,  "e": 21.94,"m": 10.0, "mm": 6.0,  "Da": 12, "p": 1.75},
    "M14": {"s": 22,  "e": 25.40,"m": 11.0, "mm": 7.0,  "Da": 14, "p": 2.0},
    "M16": {"s": 24,  "e": 27.71,"m": 13.0, "mm": 8.0,  "Da": 16, "p": 2.0},
    "M18": {"s": 27,  "e": 31.18,"m": 15.0, "mm": 9.0,  "Da": 18, "p": 2.5},
    "M20": {"s": 30,  "e": 34.64,"m": 16.0, "mm": 10.0, "Da": 20, "p": 2.5},
    "M22": {"s": 32,  "e": 36.95,"m": 18.0, "mm": 11.0, "Da": 22, "p": 2.5},
    "M24": {"s": 36,  "e": 41.57,"m": 19.0, "mm": 12.0, "Da": 24, "p": 3.0},
    "M27": {"s": 41,  "e": 47.32,"m": 22.0, "mm": 14.0, "Da": 27, "p": 3.0},
    "M30": {"s": 46,  "e": 53.05,"m": 24.0, "mm": 15.0, "Da": 30, "p": 3.5},
    "M33": {"s": 50,  "e": 57.74,"m": 26.0, "mm": 16.0, "Da": 33, "p": 3.5},
    "M36": {"s": 55,  "e": 63.51,"m": 29.0, "mm": 18.0, "Da": 36, "p": 4.0},
    "M39": {"s": 60,  "e": 69.28,"m": 31.0, "mm": 19.0, "Da": 39, "p": 4.0},
    "M42": {"s": 65,  "e": 75.06,"m": 34.0, "mm": 21.0, "Da": 42, "p": 4.5},
}


#TODO : régler le problème du facteur de conversion :
fact = 0.264583  # pour les épaisseurs uniquement

class Ecrou(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--diametre", default="M6")
        pars.add_argument("--type", default="H")
        pars.add_argument("--trait_fort", type=float, default=0.4)
        pars.add_argument("--trait_fin", type=float, default=0.2)
        #pars.add_argument("--dessiner_rondelle", default="false")

    def effect(self):
        dim = self.options.diametre
        type = self.options.type

        # on récupère le dictionnaire associé à l'écrou
        d = ECROU_H[dim]

        # puis les dimensions caractéristiques...
        s, e, Da, p = d["s"], d["e"], d["Da"], d["p"]
        # ... ainsi que l'épaisseur m en fonction du type
        m = d["mm"] if type == "HM" else d["m"]  # sinon correspond à "H"


        # styles du trait
        fort = self.options.trait_fort*fact
        sf = f"{fort}mm"
        trait_fort = f"stroke:#000;stroke-width:{sf};fill:none;stroke-linecap:round;"


        # calque et groupe
        layer = self.svg.get_current_layer()
        g = Group(label=f"Écrou {type} {dim}")
        layer.add(g)

        # position de référence (point intersection de l'axe de vis et du plan de séparation tête/corps)
        #TODO: à modifier ?
        #TODO: regarder la géométrie de l'écrou mince
        x0, y0 = 0, 0

        # tete de vis
        ecrou = inkex.PathElement()
        ecrou.set("d",
            # gauche
            f"M {x0},{y0 + (e+Da)/4}" f"L {x0},{y0 - (e+Da)/4}"
            f"M {x0 - 0.85*m}, {y0 - e/2}"
            f"C {x0 - 1.05*m},{y0 - e/2 + (e - Da)/7} {x0 - 1.05*m},{y0 - Da/2 - (e - Da)/7} {x0 - 0.85*m},{y0 - Da/2}"
            f"M {x0 - 0.85*m}, {y0 + e/2}"
            f"C {x0 - 1.05*m},{y0 + e/2 - (e - Da)/7} {x0 - 1.05*m},{y0 + Da/2 + (e - Da)/7} {x0 - 0.85*m},{y0 + Da/2}"
            f"M {x0 - 0.85*m}, {y0 + Da/2}"
            f"C {x0 - 1.05*m},{y0 + (Da)/3.5} {x0 - 1.05*m},{y0 - Da/3.5} {x0 - 0.85*m},{y0 - Da/2}"

            # centre
            f"M {x0 - 0.85*m},{y0 + e/2}" f"L {x0 - 0.15*m},{y0 + e/2}"
            f"M {x0 - 0.85*m},{y0 - e/2}" f"L {x0 - 0.15*m},{y0 - e/2}"
            f"M {x0 - 0.85*m},{y0 + Da/2}" f"L {x0 - 0.15*m},{y0 + Da/2}"
            f"M {x0 - 0.85*m},{y0 - Da/2}" f"L {x0 - 0.15*m},{y0 - Da/2}"
            # droite
            f"M {x0 - m},{y0 + (e+Da)/4}" f"L {x0 - m},{y0 - (e+Da)/4}"
            f"M {x0 - 0.15*m}, {y0 - e/2}"
            f"C {x0 + 0.05*m},{y0 - e/2 + (e - Da)/7} {x0 + 0.05*m},{y0 - Da/2 - (e - Da)/7} {x0 - 0.15*m},{y0 - Da/2}"
            f"M {x0 - 0.15*m}, {y0 + e/2}"
            f"C {x0 + 0.05*m},{y0 + e/2 - (e - Da)/7} {x0 + 0.05*m},{y0 + Da/2 + (e - Da)/7} {x0 - 0.15*m},{y0 + Da/2}"
            f"M {x0 - 0.15*m}, {y0 + Da/2}"
            f"C {x0 + 0.05*m},{y0 + (Da)/3.5} {x0 + 0.05*m},{y0 - Da/3.5} {x0 - 0.15*m},{y0 - Da/2}"
            )
        ecrou.style = trait_fort
        g.add(ecrou)


        #self.msg(f"Écrou {dim} dressiné: trait fort={sf}, trait fin={sn}")

if __name__ == "__main__":
    Ecrou().run()
