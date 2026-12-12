# ISO Library for Inkscape

Technical drawing extension suite for Inkscape (ISO / DIN mechanical elements), built for Inkscape 1.4.x on Ubuntu. English is the default language, with French support for messages and generated group labels.

## Features

* Standardized line styles (thick, thin, dashed, mixed/axis) in millimeters converted to SVG pixels.
* Optional white background mask behind sectioned parts so they sit cleanly over hatch patterns.
* Positioning (`x0`, `y0` in mm), rotation angle (deg), and global scale factor.
* Dimension range checks with strict clamping or warning-only mode where applicable.
* Bilingual messages and group labels (`en` default, `fr` optional).

## Repository Structure

```text
iso-library/
├── .gitignore
├── README.md
├── install.sh
├── src/
│   └── extensions/
│       ├── iso_common.py
│       ├── iso_tables.py
│       ├── iso-washer.inx
│       ├── iso-washer.py
│       ├── iso-nut.inx
│       ├── iso-nut.py
│       ├── iso-screw.inx
│       ├── iso-screw.py
│       ├── iso-key.inx
│       ├── iso-key.py
│       ├── iso-bearing.inx
│       └── iso-bearing.py
└── tests/
    └── test_smoke.py
```

## Quick Start (Ubuntu / Inkscape 1.4)

```bash
./install.sh          # English default
./install.sh --lang fr
```

Restart Inkscape whenever `.inx` files are added or modified. Python script changes (`.py`) take effect on the next run without restarting Inkscape.

## Modules

* **Washer (`iso-washer`)** — Flat normal (ISO 7089), flat large (ISO 7093), flat narrow (ISO 7092), and spring lock Grower (DIN 127).
* **Nut (`iso-nut`)** — Hex `H` (ISO 4032), thin hex `HM` (ISO 4035), and slotted `KM` (DIN 981) paired with lock washer `MB` (DIN 5406) *(in progress)*.
* **Screw (`iso-screw`)** — `CHC` (ISO 4762) and `H` (ISO 4014) *(in progress)*.
* **Key (`iso-key`)** — Parallel keys forms A and B (DIN 6885) *(planned)*.
* **Bearing (`iso-bearing`)** — Rolling bearings *(planned)*.

## License

MIT

---

# Bibliothèque ISO pour Inkscape

Suite d'extensions de dessin technique pour Inkscape (éléments mécaniques ISO / DIN), conçue pour Inkscape 1.4.x sous Ubuntu. L'anglais est la langue par défaut, avec prise en charge du français pour les messages et les libellés de groupes générés.

## Fonctionnalités

* Styles de traits normalisés (fort, fin, interrompu, mixte/axe) saisis en millimètres et convertis en pixels SVG.
* Masque blanc optionnel derrière les pièces en coupe afin de les superposer proprement aux hachures.
* Positionnement (`x0`, `y0` en mm), angle de rotation (degrés) et échelle globale.
* Contrôle des plages dimensionnelles avec recadrage strict ou avertissement seul selon le module.
* Messages et noms de groupes bilingues (`en` par défaut, `fr` en option).

## Arborescence du dépôt

```text
iso-library/
├── .gitignore
├── README.md
├── install.sh
├── src/
│   └── extensions/
│       ├── iso_common.py
│       ├── iso_tables.py
│       ├── iso-washer.inx
│       ├── iso-washer.py
│       ├── iso-nut.inx
│       ├── iso-nut.py
│       ├── iso-screw.inx
│       ├── iso-screw.py
│       ├── iso-key.inx
│       ├── iso-key.py
│       ├── iso-bearing.inx
│       └── iso-bearing.py
└── tests/
    └── test_smoke.py
```

## Démarrage rapide (Ubuntu / Inkscape 1.4)

```bash
./install.sh          # Anglais par défaut
./install.sh --lang fr
```

Redémarrer Inkscape à chaque ajout ou modification de fichiers `.inx`. Les modifications des scripts Python (`.py`) sont prises en compte dès l'exécution suivante sans redémarrer Inkscape.

## Modules

* **Rondelle (`iso-washer`)** — Plate normale (ISO 7089), plate large (ISO 7093), plate étroite (ISO 7092) et rondelle Grower (DIN 127).
* **Écrou (`iso-nut`)** — Hexagonal `H` (ISO 4032), hexagonal bas `HM` (ISO 4035) et à encoches `KM` (DIN 981) systématiquement associé à sa rondelle frein `MB` (DIN 5406) *(en cours)*.
* **Vis (`iso-screw`)** — `CHC` (ISO 4762) et `H` (ISO 4014) *(en cours)*.
* **Clavette (`iso-key`)** — Clavettes parallèles formes A et B (DIN 6885) *(prévu)*.
* **Roulement (`iso-bearing`)** — Roulements *(prévu)*.

## Licence

MIT