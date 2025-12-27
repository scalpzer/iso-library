#!/usr/bin/env python3
import inkex
from inkex import Group, Rectangle, Line, Path, PathElement

# source : https://www.h7g6.fr/data/article/92/dimensions-des-tetes-vis

# Vis hexagonale - ISO 4014 (partiellement filetée) - vue extérieure 
H = {
    "M2":  {"s": 4,   "e": 4.62, "k": 1.4, "Da": 2,  "Lmin": 6,  "Lmax": 40,  "Lfmin": 4,  "Lfmax": 20,  "p": 0.4},
    "M2.5":{"s": 5,   "e": 5.77, "k": 1.7, "Da": 2.5,"Lmin": 8,  "Lmax": 50,  "Lfmin": 6,  "Lfmax": 25,  "p": 0.45},
    "M3":  {"s": 5.5, "e": 6.35, "k": 2,   "Da": 3,  "Lmin": 8,  "Lmax": 60,  "Lfmin": 6,  "Lfmax": 30,  "p": 0.5},
    "M4":  {"s": 7,   "e": 8.08, "k": 2.8, "Da": 4,  "Lmin": 10, "Lmax": 70,  "Lfmin": 8,  "Lfmax": 35,  "p": 0.7},
    "M5":  {"s": 8,   "e": 9.24, "k": 3.5, "Da": 5,  "Lmin": 12, "Lmax": 80,  "Lfmin": 10, "Lfmax": 40,  "p": 0.8},
    "M6":  {"s": 10,  "e": 11.55,"k": 4,   "Da": 6,  "Lmin": 16, "Lmax": 100, "Lfmin": 14, "Lfmax": 50,  "p": 1},
    "M8":  {"s": 13,  "e": 15.01,"k": 5.3, "Da": 8,  "Lmin": 20, "Lmax": 130, "Lfmin": 16, "Lfmax": 60,  "p": 1.25},
    "M10": {"s": 17,  "e": 19.63,"k": 6.4, "Da": 10, "Lmin": 25, "Lmax": 160, "Lfmin": 20, "Lfmax": 70,  "p": 1.5},
    "M12": {"s": 19,  "e": 21.94,"k": 7.5, "Da": 12, "Lmin": 30, "Lmax": 200, "Lfmin": 24, "Lfmax": 80,  "p": 1.75},
    "M14": {"s": 22,  "e": 25.40,"k": 8.8, "Da": 14, "Lmin": 35, "Lmax": 240, "Lfmin": 28, "Lfmax": 90,  "p": 2},
    "M16": {"s": 24,  "e": 27.71,"k": 10,  "Da": 16, "Lmin": 40, "Lmax": 260, "Lfmin": 32, "Lfmax": 100, "p": 2},
    "M18": {"s": 27,  "e": 31.18,"k": 11.5,"Da": 18, "Lmin": 45, "Lmax": 280, "Lfmin": 36, "Lfmax": 110, "p": 2.5},
    "M20": {"s": 30,  "e": 34.64,"k": 12.5,"Da": 20, "Lmin": 50, "Lmax": 300, "Lfmin": 40, "Lfmax": 120, "p": 2.5},
    "M22": {"s": 32,  "e": 36.95,"k": 14,  "Da": 22, "Lmin": 55, "Lmax": 320, "Lfmin": 44, "Lfmax": 130, "p": 2.5},
    "M24": {"s": 36,  "e": 41.57,"k": 15,  "Da": 24, "Lmin": 60, "Lmax": 360, "Lfmin": 48, "Lfmax": 140, "p": 3},
    "M27": {"s": 41,  "e": 47.32,"k": 17,  "Da": 27, "Lmin": 70, "Lmax": 400, "Lfmin": 56, "Lfmax": 160, "p": 3},
    "M30": {"s": 46,  "e": 53.05,"k": 18.7,"Da": 30, "Lmin": 80, "Lmax": 450, "Lfmin": 64, "Lfmax": 180, "p": 3.5},
    "M33": {"s": 50,  "e": 57.74,"k": 21,  "Da": 33, "Lmin": 90, "Lmax": 500, "Lfmin": 72, "Lfmax": 200, "p": 3.5},
    "M36": {"s": 55,  "e": 63.51,"k": 22.5,"Da": 36, "Lmin": 100,"Lmax": 550, "Lfmin": 80, "Lfmax": 220, "p": 4},
    "M39": {"s": 60,  "e": 69.28,"k": 25,  "Da": 39, "Lmin": 110,"Lmax": 600, "Lfmin": 88, "Lfmax": 240, "p": 4},
    "M42": {"s": 65,  "e": 75.06,"k": 26,  "Da": 42, "Lmin": 120,"Lmax": 650, "Lfmin": 96, "Lfmax": 260, "p": 4.5},
}


#TODO : régler le problème du facteur de conversion :
fact = 0.264583  # pour les épaisseurs uniquement

class Vis_H(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--diametre", default="M6")
        pars.add_argument("--trait_fort", type=float, default=0.4)
        pars.add_argument("--trait_fin", type=float, default=0.2)
        pars.add_argument("--L_vis", type=int, default=16)
        pars.add_argument("--L_filet", type=int, default=12)
        pars.add_argument("--dessiner_axe", default="true")
        pars.add_argument("--dessiner_taraudborgne", default="true")

    def effect(self):
        dim = self.options.diametre
        L = self.options.L_vis
        Lf = self.options.L_filet

        def str2bool(val):
            if val is None:
                return False
            return str(val).lower() in ("1", "true", "yes") 

        dessiner_axe = str2bool(self.options.dessiner_axe)
        dessiner_taraudborgne = str2bool(self.options.dessiner_taraudborgne)


        d = H[dim] # on récupère le dictionnaire associé à notre vis

        # puis les dimensions caractéristiques
        s, e, k, Da, p = d["s"], d["e"], d["k"], d["Da"], d["p"] 
        Lmin, Lmax, Lfmin, Lfmax = d["Lmin"], d["Lmax"], d["Lfmin"], d["Lfmax"]

        # vérification de conformité
        erreurs = []
        if not (Lmin <= L <= Lmax):
            erreurs.append(f" - accepté : {Lmin} mm < longueur de vis < {Lmax} mm")
        if not (Lfmin <= Lf <= Lfmax):
            erreurs.append(f" - accepté : {Lfmin} mm < longueur du filet < {Lfmax} mm")
        if erreurs:
            raise ValueError(f"Dimensions de vis {dim} non conformes :\n" + "\n".join(erreurs))
        
        L, Lf = L, Lf

        # styles des traits
        fort = self.options.trait_fort*fact
        fin = self.options.trait_fin*fact
        off_ep_ff = 1.885*(fort - fin)  # pour aligner les bords des traits forts/fins lorsqu'ils sont sur la même ligne (empirique)
        sf = f"{fort}mm"
        sn = f"{fin}mm"
        trait_fort = f"stroke:#000;stroke-width:{sf};fill:none;stroke-linecap:round;"
        trait_fort_plat = f"stroke:#000;stroke-width:{sf};fill:none;"
        trait_fin = f"stroke:#000;stroke-width:{sn};fill:none;stroke-linecap:round;"
        trait_fin_plat = f"stroke:#000;stroke-width:{sn};fill:none;"
        trait_cache = f"stroke:#000;stroke-width:{sn};stroke-dasharray:{4*fact},{2*fact};fill:none;stroke-linecap:round;"
        mixte = f"{20*fact},{3*fact},{2*fact},{3*fact}"
        trait_mixte = f"stroke:#000;stroke-width:{sn};stroke-dasharray:{mixte};fill:none;stroke-linecap:round;"


        # calque et groupe
        layer = self.svg.get_current_layer()
        g = Group(label=f"Vis H {dim}")
        layer.add(g)

        # position de référence (point intersection de l'axe de vis et du plan de séparation tête/corps)
        #TODO: à modifier ?
        x0, y0 = 0, 0

        diff = 1.2268 * p  # pour les chanfreins à 45 deg

        # tete de vis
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
            # arc sup.
            f"M {x0 - 1.12*k}, {y0 + e/2}"
            f"C {x0 - 1.427*k},{y0 + e/2 - (e - Da)/7} {x0 - 1.427*k},{y0 + Da/2 + (e - Da)/7} {x0 - 1.12*k},{y0 + Da/2}"
            # arc inf.
            f"M {x0 - 1.12*k}, {y0 - e/2}"
            f"C {x0 - 1.427*k},{y0 - e/2 + (e - Da)/7} {x0 - 1.427*k},{y0 - Da/2 - (e - Da)/7} {x0 - 1.12*k},{y0 - Da/2}"
            # arc centrale
            f"M {x0 - 1.12*k}, {y0 + Da/2}"
            f"C {x0 - 1.427*k},{y0 + (Da)/3.5} {x0 - 1.427*k},{y0 - Da/3.5} {x0 - 1.12*k},{y0 - Da/2}")
        tete.style = trait_fort
        g.add(tete)
        
        off = float(fort) # gestion des traits de séparation

        # corps de la vis (et son chanfrein)
        corps = inkex.PathElement()
        corps.set("d",
            f"M {x0},{y0 + Da/2}"
            f"L {x0 + L},{y0 + Da/2}"
            f"L {x0 + L + diff/2},{y0 + Da/2 - diff/2}"
            f"L {x0 + L + diff/2},{y0 - Da/2 + diff/2}"
            f"L {x0 + L},{y0 - Da/2}"
            f"L {x0},{y0 - Da/2}")
        corps.style = trait_fort
        g.add(corps)
        sep_filet = inkex.PathElement()
        sep_filet.set("d",
            f"M {x0 + L - Lf + off},{y0 + Da/2}"
            f"L {x0 + L - Lf + off},{y0 - Da/2}")
        sep_filet.style = trait_fort
        g.add(sep_filet)
        sep_chanfrein = inkex.PathElement()
        sep_chanfrein.set("d",
            f"M {x0 + L - off},{y0 + Da/2}"
            f"L {x0 + L - off},{y0 - Da/2}")
        sep_chanfrein.style = trait_fort
        g.add(sep_chanfrein)

        # filet
        Df = Da - diff - 2*off_ep_ff
        filet = inkex.PathElement()
        filet.set("d",
            f"M {x0 + L - Lf - diff},{y0 + Da/2}"
            f"L {x0 + L - Lf},{y0 + Df/2 - off_ep_ff}"
            f"L {x0 + L + diff/2},{y0 + Df/2 - off_ep_ff}"
            f"M {x0 + L - Lf - diff},{y0 - Da/2}"
            f"L {x0 + L - Lf},{y0 - Df/2 + off_ep_ff}"
            f"L {x0 + L + diff/2},{y0 - Df/2 + off_ep_ff}")
        filet.style = trait_fin
        g.add(filet)
        filet_bas = inkex.PathElement()

        # taraudage borgne
        if dessiner_taraudborgne:
            taraudage = inkex.PathElement()
            taraudage.set("d",
                f"M {x0 + L + diff/2},{y0 + Df / 2}"
                f"L {x0 + L + diff/2 + 7 * p},{y0 + Df / 2}"
                f"L {x0 + L + diff/2 + 7 * p + Df / 4},{y0}"
                f"L {x0 + L + diff/2 + 7 * p},{y0 - Df / 2}"
                f"L {x0 + L + diff/2},{y0 - Df / 2}"
                f"M {x0 + L + diff/2 + 3.5 * p},{y0 + Da / 2 + 2*off_ep_ff}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 - Da / 2 - 2*off_ep_ff}"
                f"M {x0 + L + diff/2 + 7 * p - off},{y0 + Df / 2}" f"L {x0 + L + diff/2 + 7 * p - off},{y0 - Df / 2}")
            taraudage.style = trait_fort_plat
            g.add(taraudage)

            
            filettaraud = inkex.PathElement()
            filettaraud.set("d",
                f"M {x0 + L},{y0 + Da / 2 + off_ep_ff}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 + Da / 2 + off_ep_ff}"
                f"M {x0 + L},{y0 - Da / 2 - off_ep_ff}" f"L {x0 + L + diff/2 + 3.5 * p},{y0 - Da / 2 - off_ep_ff}"
                )
            filettaraud.style = trait_fin_plat
            g.add(filettaraud)
        
        # dessiner le trait d'axe
        if dessiner_axe:
            if dessiner_taraudborgne:
                L_axe = L + k + 7*p + Da/2 + 40*fact
            else:
                L_axe = L + k + 40*fact
            axe = inkex.PathElement()
            axe.set("d",
                f"M {x0 - 20*fact - 1.1*k},{y0}" f"L {x0 + L_axe - 20*fact - 1.1*k},{y0}"
                f"M {x0 - 20*fact - 1.1*k},{y0}" f"L {x0 + L_axe - 20*fact - 1.1*k},{y0}"
                )
            axe.style = trait_mixte
            g.add(axe)


        #self.msg(f"Vis {dim} drawn: thick={sf}, thin={sn}")

if __name__ == "__main__":
    Vis_H().run()
