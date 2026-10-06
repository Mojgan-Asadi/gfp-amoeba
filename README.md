# gfp-amoeba

AMOEBA parameters for the HBDI- chromophore and for the solvents used in the
solvent simulations. Work in progress.

## Contents

```
parameters/hbdi_anion/
    hbdi_anion_27atoms.xyz      HBDI- (27 atoms), Tinker xyz
    hbdi_anion_27atoms.key      parameters for this molecule

parameters/insitu_chromophore/
    insitu_chromophore_48atoms.xyz    48-atom chromophore, Tinker xyz
    insitu_chromophore_48atoms.key    parameters for this molecule

parameters/solvents/<solvent>/
    amoeba09_solv.prm           force-field file used for that solvent
    final.xyz, final.key        the solvent molecule and its parameters
                                (not present for water)
```

`amoeba09_solv.prm` is the complete force-field file used in the simulation of
that solvent. It includes the HBDI- parameters. Water uses the water model
that is part of the AMOEBA force field, so it has no separate molecule files.

The first line of each `.key` file originally pointed to a file in a local
Poltype2 installation (`ParameterFiles/amoebabio18_header.prm`). Only the
directory part of that path was removed.

<!--
TODO before this repository is made public (delete this block afterwards):
- hbdi_anion_27atoms.key: three force constants differ from the raw Poltype2 output
  (see gfp-amoeba_provenance_v2.txt on Sherlock). Say how and why in the README and the SI.
- state which atom numbering Figure S2 shows, and make sure it matches these .xyz files
- add authors, paper reference and DOI, software versions, license
- state the simulation settings, checked against the key files of each run
-->
