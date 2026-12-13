# trim_flanks.py
# CRO was cut out of the tleap pdb, so the residue before it still has an OXT
# and the residue after it has three N-terminal H. delete the OXT and two of
# the three H so CRO can be bonded in.
#
# usage: python3 trim_flanks.py protein.pdb cro.pdb out.pdb

import sys, math

prot, cro, out = sys.argv[1:4]

# x, y, z from a pdb line
xyz = lambda l: [float(l[30:38]), float(l[38:46]), float(l[46:54])]

P = open(prot).read().splitlines()
C = [l for l in open(cro) if l.startswith(("ATOM", "HETATM"))]
get = lambda nm: next(xyz(l) for l in C if l[12:16].strip() == nm)

# N1 of CRO bonds to the residue before, C3 to the residue after
n1, c3 = get("N1"), get("C3")

idx = [i for i, l in enumerate(P) if l.startswith("ATOM")]
nm = lambda i: P[i][12:16].strip()

# flanking backbone atoms = the C closest to N1 and the N closest to C3
prev = min((i for i in idx if nm(i) == "C"), key=lambda i: math.dist(xyz(P[i]), n1))
nxt = min((i for i in idx if nm(i) == "N"), key=lambda i: math.dist(xyz(P[i]), c3))
print(f"before CRO: residue {P[prev][17:26]}  C...N1 {math.dist(xyz(P[prev]), n1):.2f} A")
print(f"after  CRO: residue {P[nxt][17:26]}  N...C3 {math.dist(xyz(P[nxt]), c3):.2f} A")

# OXT on the residue before CRO
drop = {i for i in idx if P[i][22:26] == P[prev][22:26] and nm(i) == "OXT"}

# keep the N-H farthest from C3, drop the other two
hs = [i for i in idx if P[i][22:26] == P[nxt][22:26] and nm(i) in ("H1", "H2", "H3")]
keep = max(hs, key=lambda i: math.dist(xyz(P[i]), c3))
drop |= {i for i in hs if i != keep}
print("deleting:", [P[i][12:26] for i in sorted(drop)], " keeping", P[keep][12:16])

open(out, "w").write("\n".join(l for i, l in enumerate(P) if i not in drop) + "\n")
