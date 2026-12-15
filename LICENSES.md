# Licences

This repository's own scripts, `sources.json` and `index.json` are under the Apache License 2.0 ([LICENSE](LICENSE)).

**Each app's templates and demos stay under that app's own licence, whose file sits in its folder**
(`apps/[app id]/LICENSE`). Third-party material inside them keeps the credit and licence that the app's own credits
file gives; those files are copied unchanged into `apps/[app id]/CREDITS.md`. Each item in `index.json` carries its
licence and a short credit, so FormPortal shows them beside the Download.

## Apps

| App | Folder | Licence of the app | Licence of its items | Third-party material and its licence | Credits |
| --- | --- | --- | --- | --- | --- |
| FormAT | `apps/format` | Apache-2.0 | Apache-2.0 | Solar System demo: figures and pictures from NASA and other public sources, public domain | `apps/format/CREDITS.md` |
| FormCel | `apps/formcel` | Apache-2.0 | Apache-2.0 | None | |
| FormChem | `apps/formchem` | Apache-2.0 | Apache-2.0; Common drugs: Apache-2.0 and public domain (PubChem) | Morphine and codeine in Common drugs start from PubChem's 2D depiction coordinates (NCBI, public domain), as FormChem's `NOTICE.md` says; every other structure is drawn for FormChem | |
| FormCite | `apps/formcite` | GPL-3.0-only | Citation styles: CC-BY-SA-3.0 (40, from the Citation Style Language project) and Apache-2.0 (`formcite-plain-author-date`); library starters: GPL-3.0-only | 40 CSL styles from the Citation Style Language project's style repository, unmodified, each naming its authors in its own `<info>` block (CC BY-SA 3.0) | `apps/formcite/CREDITS.md` |
| FormCut | `apps/formcut` | Apache-2.0 | Pexels License; CC0-1.0 | Footage and a picture by Pexels creators (Pexels License); a piano piece in the public domain (CC0 1.0) | `apps/formcut/CREDITS.md` |
| FormDesign | `apps/formdesign` | Apache-2.0 | Apache-2.0 | None | |
| FormEncoder | `apps/formencoder` | Apache-2.0 | Pexels License; public domain | Footage by Pexels creators (Pexels License); public-domain sound | `apps/formencoder/CREDITS.md` |
| form.ext | `apps/formext` | GPL-3.0 | Templates: Apache-2.0 (`apps/formext/LICENSE-templates`, form.ext's `templates/LICENSE`); demo packages: GPL-3.0 | None | |
| FormFabric | `apps/formfabric` | Apache-2.0 | Apache-2.0 | None | |
| FormLedger | `apps/formledger` | Apache-2.0 | Apache-2.0 | None: written for FormLedger | |
| FormLit | `apps/formlit` | Apache-2.0 | Pexels License; CC0-1.0; NASA media guidelines | Photographs by Pexels photographers (Pexels License); the NASA Blue Marble image (NASA media guidelines); a piano excerpt (CC0 1.0) | `apps/formlit/CREDITS.md` |
| FormPDF | `apps/formpdf` | Apache-2.0 | Apache-2.0; public domain | Alice's Adventures in Wonderland and its illustrations (Project Gutenberg, public domain in the USA); NASA Apollo 11 Mission Report pages (NASA, public use permitted) | `apps/formpdf/CREDITS.md` |
| FormPromo | `apps/formpromo` | GPL-3.0-only | GPL-3.0-only | None: the templates and their posters are made by FormPromo | |
| FormRef | `apps/formref` | Apache-2.0 | Apache-2.0 | Pictures from public-domain and openly licensed sources, one under CC BY 4.0, each credited per picture | `apps/formref/CREDITS.md` |
| FormDeck | `apps/formslide` | Apache-2.0 | Pexels License; public domain (NASA); CC BY 4.0 (ESA/Hubble) | Photographs by Pexels photographers (Pexels License); NASA pictures (public domain); the Hubble Ultra Deep Field (CC BY 4.0) | `apps/formslide/CREDITS.md` |
| FormShot | `apps/formshot` | Apache-2.0 | Apache-2.0 | None: written for FormShot | |
| FormSubstrate | `apps/formsubstrate` | GPL-3.0-only | GPL-3.0-only | None: written for FormSubstrate | |
| FormTxt | `apps/formtxt` | Apache-2.0 | Apache-2.0 | None: the demo documents are made for the app | `apps/formtxt/CREDITS.md` |
| FormVFX | `apps/formvfx` | Apache-2.0 | Text animators: Apache-2.0; demos: Pexels License | Footage and photographs by Pexels creators (Pexels License) | `apps/formvfx/CREDITS.md` |
| FormVis | `apps/formvis` | Apache-2.0 | Pexels License | Photographs by Pexels photographers (Pexels License) | `apps/formvis/CREDITS.md` |
| FormWav | `apps/formwav` | Apache-2.0 | CC0-1.0; public domain | Recordings, stems and loops in the public domain or under CC0 (Internet Archive) | `apps/formwav/CREDITS.md` |
| FormWeb | `apps/formweb` | Apache-2.0 | Templates: Apache-2.0; demo sites, each its own: Apache-2.0 and OFL-1.1 (fonts) for all eight, with NASA media guidelines for Lowlight and Looking Back and CC BY 4.0 (ESA/Hubble) for Lowlight | Lowlight: NASA pictures (NASA media guidelines) and the Hubble Ultra Deep Field, credit "NASA, ESA, S. Beckwith (STScI) and the HUDF Team" (CC BY 4.0); Looking Back: NASA pictures (NASA media guidelines); Harbour Ferries and the five starters (Coldmere Plumbing, Northfold Studio, The Slow Allotment, Wenlow Type Day, Fernhollow Pottery): none, their pictures are drawn for the site; fonts embedded in every demo site, IBM Plex Mono, Inter, Oswald, Playfair Display, Source Serif 4, Space Grotesk and Work Sans (SIL OFL 1.1, `apps/formweb/LICENSE-OFL-*.txt`) | `apps/formweb/CREDITS.md` |

## Licences used

- **Apache-2.0**: Apache License 2.0, as in each app's `LICENSE`.
- **GPL-3.0**: GNU General Public License 3, as in `apps/formext/LICENSE`. **GPL-3.0-only** is the same licence
  without the "or any later version" option, as in the `LICENSE` of FormCite, FormPromo and FormSubstrate.
- **CC BY-SA 3.0**: Creative Commons Attribution-ShareAlike 3.0 Unported, <https://creativecommons.org/licenses/by-sa/3.0/>.
  FormCite's 40 CSL styles carry it in their `<rights>` element and name their authors in their `<info>` block; a
  changed style must be shared under the same licence with its authors' names kept.
- **Pexels License**: free to use and change, with no attribution required; it does not allow selling unaltered
  copies or offering the files on their own as stock. The files travel here as parts of each app's demo.
- **CC0-1.0** and **public domain**: no rights reserved.
- **CC BY 4.0**: Creative Commons Attribution 4.0 International; the full credit line must be shown, and is, in the
  item's credit and in `CREDITS.md`.
- **NASA media guidelines**: NASA content is generally not subject to copyright in the United States; NASA is to be
  acknowledged as the source.
- **SIL OFL 1.1**: SIL Open Font License 1.1, each family's text beside it.

Nothing whose licence is unknown, or that forbids redistribution or changes (NC, ND), is gathered.
