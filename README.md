# gfp-amoeba

AMOEBA force-field parameters for the anionic GFP chromophore (HBDI-) and for the
solvents used in the simulations of:

> J. M. Kirsh, M. Asadi, C.-Y. Lin, S. Mukherjee, S. D. E. Fried, C. Chen, C. Fang, Y. Mao, S. G. Boxer. Development and application of a vibrational Stark effect framework incorporating local electric fields and molecular polarization. Manuscript in preparation. 

The files are in Tinker format. Figure S2 of the Supporting Information shows the two
chromophore models with the atom numbers used here.

Two folders hold the simulation inputs and scripts: GFPuv_6LR7_HID148/ (GFPuv, PDB 6LR7) and Dronpa2_6NQJ/ (Dronpa2, PDB 6NQJ). Each has its own README.

```
parameters/
    hbdi_anion/
        hbdi_anion_27atoms.xyz            HBDI-, 27 atoms
        hbdi_anion_27atoms.key            parameters for HBDI-
    insitu_chromophore/
        insitu_chromophore_48atoms.xyz    in situ-like chromophore, 48 atoms
        insitu_chromophore_48atoms.key    parameters for this molecule
        atom_mapping.csv                  atom numbers here and in the original file
    solvents/
        Water/       amoeba09_solv.prm
        Methanol/    amoeba09_solv.prm   final.xyz   final.key
        ACN/         amoeba09_solv.prm   final.xyz   final.key
        CLF/         amoeba09_solv.prm   final.xyz   final.key
```

ACN is acetonitrile and CLF is chloroform.

## HBDI- (27 atoms)

HBDI- with a methyl group on each side of the imidazolinone ring (C12H11N2O2, charge -1).
This is the molecule used in the solvent simulations.

`hbdi_anion_27atoms.key` lists only the parameters of this molecule. Its first line refers to
`amoebabio18_header.prm`, the base parameter file that comes with Poltype2 (not included here).
The complete force-field files that already contain these parameters are in `parameters/solvents/`.

The atom types of this molecule are numbered 401-419 (Poltype2 wrote them as 501-519), which keeps
them apart from the solvent types 501 and above in the `.prm` files.

Three force constants differ from the values in the original Poltype2 key file for this molecule:

| Term | Atoms | Line in the key file | Poltype2 | This repository |
|---|---|---|---|---|
| bond | C10-H11 | `bond 417 405` | 500.0 | 400.0 |
| bond | C2-C3 and C5-C6 (aromatic C-C) | `bond 403 402`, `bond 402 403` | 578.86591 | 478.86591 |
| stretch-bend | H27-C2-C3 and H9-C6-C5 | `strbnd 416 402 403` | 5.573 | 5.473 |

## In situ-like chromophore (48 atoms)

The anionic chromophore with a peptide backbone on both sides (C18H21N4O5, charge -1):
an acetyl-NH-CH(CH(OH)CH3) group on one side of the imidazolinone ring and a
CH2-C(=O)-NH-CH3 group on the other. This is the molecule shown in panel B of Figure S2.

## Atom numbering

The atoms that the two chromophore models have in common carry the same number in both files:
the ring carbons (1-6), the ring hydrogens (7, 8, 9, 27), the bridge carbon and its hydrogen
(10, 11), the phenolate oxygen (12), the imidazolinone ring with its carbonyl and substituent
carbons (13-19, 23). For example, the phenolate oxygen is atom 12 and the carbonyl is C14=O17
in both files. The other atoms of each molecule take the remaining numbers.

The numbers of the 27-atom molecule are those of the original file. The 48-atom file was
renumbered to match; only the order of the atoms changed, not their coordinates, atom types or
bonds. `atom_mapping.csv` gives, for every atom, the number in this repository and the number in
the original file.

## Solvents

`amoeba09_solv.prm` is the complete force-field file used in the simulations of that solvent.
It contains the HBDI- parameters (atom types 401-419). For methanol, acetonitrile and chloroform
it also contains the parameters of the solvent molecule (atom types 501 and above), and
`final.xyz` and `final.key` are the solvent molecule and its Poltype2 parameters.
Water uses the AMOEBA water model and has no separate molecule files.

## How the parameters were generated

Poltype 2 was used to derive the parameters of HBDI- and of the solvent molecules, as described in
the Supporting Information (geometry optimization at MP2/6-31G*, initial multipoles at
MP2/6-311G**):

Walker, B.; Liu, C.; Wait, E.; Ren, P. Automation of AMOEBA Polarizable Force Field for Small
Molecules: Poltype 2. *J. Comput. Chem.* **2022**, *43*, 1530-1542.
https://doi.org/10.1002/jcc.26954

Changes relative to the original files:

1. In every key file of a molecule, the path on the first line was shortened to the file name
   (`parameters amoebabio18_header.prm`).
2. In `hbdi_anion_27atoms.key`, the atom types are numbered 401-419 instead of 501-519, and the
   three force constants listed above differ from the Poltype2 values.
3. In the 48-atom files, the atoms were renumbered as described under Atom numbering. The parameter
   lines of the key file are unchanged; only the atom numbers in its comment lines were updated.

## Citation

If you use these parameters, please cite the paper above. [Add the Zenodo DOI here once the
repository is archived.]

## License

[License]

## Contact

[Name, email]

<!--
TODO before this repository is made public (delete this block afterwards):
- fill in authors, journal, year, DOI, license, contact
- say why the three force constants differ from the Poltype2 key, and confirm that the file they
  were compared with is the unmodified Poltype2 output
- state how the parameters of the 48-atom molecule were derived
- decide whether to add the parameter file(s) that the protein simulations load, and whether a
  ready-to-run combined .prm for the 48-atom molecule is wanted
-->
