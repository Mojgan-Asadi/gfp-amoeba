# GFPuv (6LR7) AMOEBA MD

Inputs and scripts for the 20 ns GFPuv run used for the I-ring carbonyl field.
6LR7 is GFPuv with the nanobody LaG16 (1.67 A).

## System

- Chain A only. The nanobody (chain B) and its waters are removed; the 132 crystal waters of chain A are kept.
- Alternate conformations: A everywhere, except HIS148, which is deposited conformer B and was renamed HID (H on ND1).
- Thr203 is as in `prep/6lr7_init.pdb`. Its OG1 is 3.17 A from the phenolate O there (5.04 A in the deposited structure).
- Hydrogens on the protein and the crystal waters were added with tleap (ff14SB, TIP3P). Other protonation states are the tleap defaults.
- The chromophore (CRO, TYG) is anionic, no H on the phenol O. Hydrogens were added to the isolated chromophore
  and the ones at the covalent-link positions were deleted. The remaining N1 hydrogen was put in the peptide plane.
- CRO atom types are copied by position from the typed 6OFK chromophore (`prep/6ofk_cro_cov_2.xyz`), so all
  systems use the same HBDI types. The bonds to Phe61 and Val63 (tleap numbering) are added by `fix_cro_bonds.py`.
- 65 A water box (`make_wat_box.sh`, packmol), soaked with xyzedit (`scripts/prepare_prot.sh`).
  26,623 atoms, 7,651 waters including the crystal ones. No counterions.

## Run

Minimize to RMS 0.5, then 0.5 ns NVT and 0.5 ns NPT (Andersen thermostat, Monte Carlo barostat, 300 K, 1 atm, 1 fs),
then 20 ns production (Bussi thermostat, Monte Carlo barostat) as four 5 ns pieces. Frames and induced dipoles every 5 ps.
Settings are in `keys/`; the sbatch scripts put the parameter file name in for %PARM.
Preparation used Tinker 8.10.5, dynamics Tinker9 1.4.0-cuda.

Order: `prep/` (tleap, trim_flanks, pdbxyz, retype_cro, xyzedit append, fix_cro_bonds, sbatch_prepmin),
then `scripts/prepare_prot.sh`, `sbatch_equil.sh`, `sbatch_md.sh` and `sbatch_md_restart_5ns.sh` (three times).
pdbxyz and xyzedit need Tinker's amoebabio18.prm.

## Analysis

`analysis/MDEF_analysis.py` divides the saved induced dipoles by the atomic polarizabilities in `ef_cfg_*.yml`
to get the field on each atom, then projects it on the bond. The atom numbers in the yml files are for this system:
I-ring C=O (C2, O2, CA2) = 3643, 3644, 3645; P-ring C-O (CZ, OH, CE2) = 3655, 3656, 3654; bridge C-H (CB2, HB2, CA2) = 3649, 3667, 3645.

Trajectories (about 6.7 GB each) are not included.
