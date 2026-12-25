#!/usr/bin/env python3
"""Independent verifier for Erdős #423 census (different implementations).
1. Literal greedy definition to value 4000.
2. Terms-list sieve (bytearray) to 2^22; compare H checkpoints + hole prefix.
3. Validate holes_2e29.csv / table_2e29.csv internal consistency + hash.
Negative controls with --negative: tampered data must be rejected.
"""
import hashlib, sys

OEIS_PREFIX = [1,2,3,5,6,8,10,11,14,16,17,18,19,21,22,24,25,29,30,32]
JUL_H = {10:143,11:183,12:238,13:298,14:371,15:461,16:555,17:689,18:849,
         19:1059,20:1308,21:1637,22:2056,23:2610,24:3326,25:4302}
JUL_HASH = "37b6b4d47b94a4f5306a494140c0387ae34e07aa5abb9819493ca0bb8fab2264"
FULL_HASH = "a635b94a4c3d280523f7847a364bbb1325659fbd880ddf29efdae3ae2d76ce02"

def literal_greedy(limit):
    # Literal definition: a_k = least integer > a_{k-1} that is a sum of
    # >=2 consecutive earlier terms. Maintain the set of all such block sums.
    terms=[1,2]; termset={1,2}
    block_sums={3}
    while terms[-1]<=limit:
        v=terms[-1]+1
        while v not in block_sums:
            v+=1
        terms.append(v); termset.add(v)
        s=v
        for t in reversed(terms[:-1]):
            s+=t
            if s>limit+max(terms): break
            block_sums.add(s)
    return [t for t in terms if t<=limit], {t for t in termset if t<=limit}

def list_sieve(limit):
    is_term=bytearray(limit+1); is_term[1]=is_term[2]=1
    terms=[1]
    for v in range(2,limit+1):
        if not is_term[v]: continue
        block=v
        for prev in reversed(terms):
            block+=prev
            if block>limit: break
            is_term[block]=1
        terms.append(v)
    return is_term

def check_holes(holes, table):
    assert holes==sorted(holes) and len(set(holes))==len(holes), "holes not strictly increasing"
    assert holes and holes[-1]<=2**29, "hole beyond census range 2^29"
    assert len(holes)==table[-1][1], "hole count != H(2^29) in table"
    fh=hashlib.sha256(",".join(map(str,holes)).encode()).hexdigest()
    assert fh==FULL_HASH, "full hole-list hash mismatch"
    for e,h in JUL_H.items():
        got=sum(1 for x in holes if x<=2**e)
        assert got==h, f"H(2^{e})={got} != July2026 {h}"
    jul=[x for x in holes if x<=2**25]
    h=hashlib.sha256(",".join(map(str,jul)).encode()).hexdigest()
    assert h==JUL_HASH, "hole hash through 2^25 mismatch vs July 2026"
    for X,H,terms,_ in table:
        got=sum(1 for x in holes if x<=X)
        assert got==H and X-H==terms, f"table mismatch at X={X}"
    runs=[]; i=0
    while i<len(holes):
        j=i
        while j+1<len(holes) and holes[j+1]==holes[j]+1: j+=1
        if j>i: runs.append((holes[i],holes[j]))
        i=j+1
    assert all(b<=395 for a,b in runs), f"unexpected hole run above 395: {runs}"
    odd=[x for x in holes if x&1]
    spacings=[holes[i+1]-holes[i] for i in range(len(holes)-1)]
    return runs, odd, max(spacings)

def main():
    terms,termset=literal_greedy(4000)
    assert terms[:20]==OEIS_PREFIX, "OEIS prefix mismatch"
    is_term=list_sieve(2**22)
    for v in range(1,4001):
        assert bool(is_term[v])==(v in termset), f"literal vs sieve mismatch at {v}"
    holes=[int(l) for l in open("holes_2e29.csv").read().splitlines()[1:] if l.strip()]
    table=[]
    for l in open("table_2e29.csv").read().splitlines()[1:]:
        X,H,T,d=l.split(","); table.append((int(X),int(H),int(T),float(d)))
    # sieve holes to 2^22 must equal census hole prefix
    sieve_holes=[v for v in range(1,2**22+1) if not is_term[v]]
    assert sieve_holes==[x for x in holes if x<=2**22], "sieve vs census holes mismatch"
    runs,odd,maxsp=check_holes(holes,table)
    full=hashlib.sha256(",".join(map(str,holes)).encode()).hexdigest()
    print(f"OK literal<=4000, list-sieve<=2^22, census holes={len(holes)} "
          f"H(2^29)={sum(1 for x in holes if x<=2**29)} odd={len(odd)} "
          f"last_odd={odd[-1]} max_spacing={maxsp} runs={runs}")
    print("sha256_holes_2e29_comma_joined",full)
    if "--negative" in sys.argv:
        for name,tampered in [("extra hole",holes+[999999937]),
                              ("dropped hole",holes[:-1]),
                              ("shifted hole",holes[:-1]+[holes[-1]+2])]:
            try:
                check_holes(sorted(tampered),table); print("NEGATIVE CONTROL FAILED:",name); sys.exit(1)
            except AssertionError:
                print("negative control correctly rejected:",name)
    print("ALL CHECKS PASSED")

if __name__=="__main__":
    main()
