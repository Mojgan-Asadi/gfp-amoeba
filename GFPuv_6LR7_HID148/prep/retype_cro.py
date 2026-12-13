# retype_cro.py
# copy the atom types of the typed 6OFK chromophore (6ofk_cro_cov_2.xyz) onto a
# new CRO xyz (from pdbxyz), so every protein uses the same HBDI types.
# heavy atoms are matched by order, H by the heavy atom they sit on.
# stops if the bonds or the H counts differ from 6OFK.
#
# usage: python3 retype_cro.py typed_template.xyz new_cro.xyz out.xyz

import sys

def read(fn):
    L = open(fn).read().splitlines(); n = int(L[0].split()[0]); A = {}
    for ln in L[1:n+1]:
        t = ln.split()
        A[int(t[0])] = dict(name=t[1], xyz=t[2:5], typ=int(t[5]), nb=[int(x) for x in t[6:]])
    return L[0], A

# heavy atom indices and H indices, each in file order
def split(A):
    s = sorted(A); H = lambda i: A[i]['name'].startswith('H')
    return [i for i in s if not H(i)], [i for i in s if H(i)]

_, T = read(sys.argv[1]); hdr, N = read(sys.argv[2])

# pdbxyz sometimes lists a bond on one atom only (it happened for CZ), so add the other side
for i in sorted(N):
    for j in list(N[i]['nb']):
        if i not in N[j]['nb']:
            N[j]['nb'].append(i)
            print(f"symmetrized: atom {j} was missing bond to atom {i}")

Th, Thy = split(T); Nh, Nhy = split(N)
print(f"heavy: template {len(Th)} new {len(Nh)};  H: template {len(Thy)} new {len(Nhy)}")
if len(Th) != len(Nh): sys.exit("heavy atom counts differ")

# heavy atom number -> position in the list
tr = {a: k for k, a in enumerate(Th)}; nr = {a: k for k, a in enumerate(Nh)}
bad = False

# same heavy-atom bonds as 6OFK?
for k, (t, n) in enumerate(zip(Th, Nh)):
    tn = sorted(tr[j] for j in T[t]['nb'] if j in tr); nn = sorted(nr[j] for j in N[n]['nb'] if j in nr)
    if tn != nn: print(f"heavy atom #{k+1}: bonds differ from 6ofk {tn} vs {nn}"); bad = True

# H grouped by the heavy atom they are attached to
tH, nH = {}, {}
for h in Thy: tH.setdefault(tr[T[h]['nb'][0]], []).append(h)
for h in Nhy: nH.setdefault(nr[N[h]['nb'][0]], []).append(h)

# same number of H on each heavy atom?
for p in sorted(set(tH) | set(nH)):
    a, b = len(tH.get(p, [])), len(nH.get(p, []))
    if a != b: print(f"heavy atom #{p+1}: 6ofk has {a} H, new has {b}"); bad = True
if bad: sys.exit("fix the above in Chimera (#1 N1, #13 C3, #22 phenol O) and rerun")

# copy the types
for t, n in zip(Th, Nh): N[n]['typ'] = T[t]['typ']
for p, hs in tH.items():
    for h in nH[p]: N[h]['typ'] = T[hs[0]]['typ']

with open(sys.argv[3], 'w') as f:
    f.write(hdr + "\n")
    for i in sorted(N):
        a = N[i]
        f.write(f"{i:6d}  {a['name']:<3s}" + "".join(f"{x:>12s}" for x in a['xyz'])
                + f"{a['typ']:6d}" + "".join(f"{b:6d}" for b in a['nb']) + "\n")
