# Dronpa2 (6NQJ) AMOEBA MD

Inputs and scripts for the 20 ns Dronpa2 run used for the I-ring carbonyl field.

## System

- Chain A of 6NQJ plus 176 waters (`prep/6NQJ_Dropna2_AdditionalWater_ChainA.pdb`; the file name has a typo).
- HIS193 is HIP. Other protonation states are the tleap defaults.
- The chromophore (GYC in the files, CYG in the paper) is anionic and uses the same HBDI atom types as the other systems. How it was built is in `prep/readme.txt`.
- 65 A water box soaked with xyzedit. 26,067 atoms, 7,506 waters including the 176. No counterions (net charge about -6 e).

## Run

Same settings as the GFPuv run (the key files are identical): minimization, 0.5 ns NVT, 0.5 ns NPT, then 20 ns production, run as a 5 ns piece and a 15 ns continuation. Frames and induced dipoles every 5 ps.
Dynamics used Tinker9; the 2024 version was not recorded. Tinker9 1.4.0-cuda gives the same minimized energy for this system (-90797.44 kcal/mol, within 0.002 of the 2024 value).

## Analysis

Same scripts as the GFPuv folder. The atom numbers in `ef_cfg_*.yml` are for this system.

Trajectories are not included.
