# fix_cro_bonds.py
# after xyzedit appends CRO to the protein, pdbxyz has bonded the residue before
# CRO (its C) straight to the residue after it (its N). remove that bond and
# connect each side to CRO instead (N1 to the C before, C3 to the N after).
#
# usage: python3 fix_cro_bonds.py combined.xyz out.xyz n_protein_atoms

import sys, math

fn, out, nprot = sys.argv[1], sys.argv[2], int(sys.argv[3])

L = open(fn).read().splitlines(); n = int(L[0].split()[0]); A = {}
for ln in L[1:n+1]:
    t = ln.split()
    A[int(t[0])] = dict(name=t[1], raw=t[2:5], xyz=[float(x) for x in t[2:5]], typ=int(t[5]), nb=set(int(x) for x in t[6:]))

# CRO is the block right after the protein atoms
n1 = nprot + 1     # first atom of the CRO block (N1)
c3 = nprot + 13    # 13th atom of the CRO block (C3)
if A[n1]['typ'] != 7 or A[c3]['typ'] != 3: sys.exit("CRO N1/C3 types are not 7/3, check the typing")

d = lambda i, j: math.dist(A[i]['xyz'], A[j]['xyz'])

# the C closest to N1 and the N closest to C3 (they should be ~1.4 A away)
d1, prevC = min((d(i, n1), i) for i in range(1, nprot + 1) if A[i]['name'] == 'C')
d2, nextN = min((d(i, c3), i) for i in range(1, nprot + 1) if A[i]['name'] == 'N')
print(f"N1 {n1} -- C {prevC} ({d1:.2f} A);  C3 {c3} -- N {nextN} ({d2:.2f} A)")
if max(d1, d2) > 1.8: sys.exit("distance too long")

print("bogus bond present:", nextN in A[prevC]['nb'])
A[prevC]['nb'].discard(nextN); A[nextN]['nb'].discard(prevC)
A[prevC]['nb'].add(n1); A[n1]['nb'].add(prevC); A[c3]['nb'].add(nextN); A[nextN]['nb'].add(c3)

with open(out, 'w') as f:
    f.write(L[0] + "\n")
    for i in sorted(A):
        a = A[i]
        f.write(f"{i:6d}  {a['name']:<3s}" + "".join(f"{x:>12s}" for x in a['raw'])
                + f"{a['typ']:6d}" + "".join(f"{b:6d}" for b in sorted(a['nb'])) + "\n")
