#!/usr/bin/env python3
import inkex
from inkex import Group, Rectangle, Line, Path, PathElement


# source : https://www.h7g6.fr/data/article/92/dimensions-des-tetes-vis


# Vis CHC, vue extérieure - ISO 4762
CHC = {
    "M2":  {"dk": 3.8,  "Da": 2.6, "k": 2,  "s": 1.5, "t": 1,  "Lmin": 6,  "Lmax": 25, "Lfmin": 4,  "Lfmax": 20,  "p": 0.4},
    "M2.5":{"dk": 4.5,  "Da": 3.2, "k": 2.5,"s": 2,   "t": 1.2,"Lmin": 8,  "Lmax": 30, "Lfmin": 6,  "Lfmax": 25,  "p": 0.45},
    "M3":  {"dk": 5.5,  "Da": 3,   "k": 3,  "s": 2.5, "t": 1.3,"Lmin": 8,  "Lmax": 40, "Lfmin": 6,  "Lfmax": 35,  "p": 0.5},
    "M4":  {"dk": 7,    "Da": 4,   "k": 4,  "s": 3,   "t": 2,  "Lmin": 10, "Lmax": 50, "Lfmin": 8,  "Lfmax": 45,  "p": 0.7},
    "M5":  {"dk": 8.5,  "Da": 5,   "k": 5,  "s": 4,   "t": 2.5,"Lmin": 12, "Lmax": 60, "Lfmin": 10, "Lfmax": 55,  "p": 0.8},
    "M6":  {"dk": 10,   "Da": 6,   "k": 6,  "s": 5,   "t": 3,  "Lmin": 16, "Lmax": 80, "Lfmin": 14, "Lfmax": 70,  "p": 1},
    "M8":  {"dk": 13,   "Da": 8,   "k": 8,  "s": 6,   "t": 4,  "Lmin": 20, "Lmax": 100,"Lfmin": 16, "Lfmax": 85,  "p": 1.25},
    "M10": {"dk": 16,   "Da": 10,  "k": 10, "s": 8,   "t": 5,  "Lmin": 25, "Lmax": 120,"Lfmin": 20, "Lfmax": 100, "p": 1.5},
    "M12": {"dk": 18,   "Da": 12,  "k": 12, "s": 10,  "t": 6,  "Lmin": 30, "Lmax": 140,"Lfmin": 24, "Lfmax": 120, "p": 1.75},
    "M14": {"dk": 21,   "Da": 14,  "k": 14, "s": 12,  "t": 7,  "Lmin": 35, "Lmax": 160,"Lfmin": 28, "Lfmax": 140, "p": 2},
    "M16": {"dk": 24,   "Da": 16,  "k": 16, "s": 14,  "t": 8,  "Lmin": 40, "Lmax": 180,"Lfmin": 32, "Lfmax": 160, "p": 2},
    "M18": {"dk": 27,   "Da": 18,  "k": 18, "s": 15,  "t": 9,  "Lmin": 45, "Lmax": 200,"Lfmin": 36, "Lfmax": 180, "p": 2.5},
    "M20": {"dk": 30,   "Da": 20,  "k": 20, "s": 17,  "t": 10, "Lmin": 50, "Lmax": 220,"Lfmin": 40, "Lfmax": 200, "p": 2.5},
    "M22": {"dk": 33,   "Da": 22,  "k": 22, "s": 19,  "t": 11, "Lmin": 55, "Lmax": 240,"Lfmin": 44, "Lfmax": 220, "p": 2.5},
    "M24": {"dk": 36,   "Da": 24,  "k": 24, "s": 19,  "t": 12, "Lmin": 60, "Lmax": 260,"Lfmin": 48, "Lfmax": 240, "p": 3},
    "M27": {"dk": 41,   "Da": 27,  "k": 27, "s": 22,  "t": 13, "Lmin": 70, "Lmax": 300,"Lfmin": 56, "Lfmax": 280, "p": 3},
    "M30": {"dk": 46,   "Da": 30,  "k": 30, "s": 24,  "t": 14, "Lmin": 80, "Lmax": 330,"Lfmin": 64, "Lfmax": 300, "p": 3.5},
    "M33": {"dk": 50,   "Da": 33,  "k": 33, "s": 27,  "t": 15, "Lmin": 90, "Lmax": 360,"Lfmin": 72, "Lfmax": 330, "p": 3.5},
    "M36": {"dk": 55,   "Da": 36,  "k": 36, "s": 30,  "t": 16, "Lmin": 100,"Lmax": 400,"Lfmin": 80, "Lfmax": 360, "p": 4},
    "M39": {"dk": 60,   "Da": 39,  "k": 39, "s": 32,  "t": 17, "Lmin": 110,"Lmax": 440,"Lfmin": 88, "Lfmax": 400, "p": 4},
    "M42": {"dk": 65,   "Da": 42,  "k": 42, "s": 34,  "t": 18, "Lmin": 120,"Lmax": 480,"Lfmin": 96, "Lfmax": 440, "p": 4.5},
}

#TODO : régler le problème du facteur de conversion :
fact = 0.264583  # pour les épaisseurs uniquement

class IsoLib(inkex.Effect):
    def add_arguments(self, pars):
        pars.add_argument("--diametre", default="M6")
        pars.add_argument("--trait_fort", type=float, default=0.4)
        pars.add_argument("--trait_fin", type=float, default=0.2)
        pars.add_argument("--L_vis", type=int, default=16)
        pars.add_argument("--L_filet", type=int, default=12)
        pars.add_argument("--dessiner_axe", default="true")
        pars.add_argument("--dessiner_empreinte", default="true")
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
        dessiner_empreinte = str2bool(self.options.dessiner_empreinte)
        dessiner_taraudborgne = str2bool(self.options.dessiner_taraudborgne)


        d = CHC[dim] # on récupère le dictionnaire associé à notre vis

        # puis les dimensions caractéristiques
        dk, Da, k, s, t, p = d["dk"], d["Da"], d["k"], d["s"], d["t"], d["p"], 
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
        g = Group(label=f"Vis CHC {dim}")
        layer.add(g)

        # position de référence (point intersection de l'axe de vis et du plan de séparation tête/corps)
        #TODO: à modifier ?
        x0, y0 = 0, 0

        diff = 1.2268 * p  # pour les chanfreins à 45 deg

        # tete de vis
        tete = inkex.PathElement()
        tete.set("d",
            f"M {x0 - k},{y0}"
            f"L {x0 - k},{y0 + dk/2}"
            f"L {x0},{y0 + dk/2}"
            f"L {x0},{y0 - dk/2}"
            f"L {x0 - k},{y0 - dk/2}"
            f"L {x0 - k},{y0}")
        tete.style = trait_fort
        g.add(tete)

        # empreinte
        if dessiner_empreinte:
            h1 = 0.577 * s   # intersections intermédiaires
            h2 = 0.288 * s   # faces horizontales
            xL = x0 - k
            xR = x0 - k + t
            xC = x0 - k + t + h1/2
            d = (f"M {xL},{y0 + h1}" f"L {xR},{y0 + h1}" f"L {xC},{y0}"
                f"M {xL},{y0 - h1}" f"L {xR},{y0 - h1}" f"L {xC},{y0}"
                f"M {xR},{y0 + h1}" f"L {xR},{y0 - h1}"
                f"M {xL},{y0 + h2}" f"L {xR},{y0 + h2}"
                f"M {xL},{y0 - h2}" f"L {xR},{y0 - h2}")
            empreinte = inkex.PathElement()
            empreinte.set("d", d)
            empreinte.style = trait_cache
            g.add(empreinte)
        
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
                f"M {x0 - 20*fact - k},{y0}" f"L {x0 + L_axe - 20*fact - k},{y0}"
                f"M {x0 - 20*fact - k},{y0}" f"L {x0 + L_axe - 20*fact - k},{y0}"
                )
            axe.style = trait_mixte
            g.add(axe)


        #self.msg(f"Vis {dim} drawn: thick={sf}, thin={sn}")

if __name__ == "__main__":
    IsoLib().run()
