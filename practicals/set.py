#Three properties, and every behavior follows from them:
#
#Unique — duplicates silently vanish
#Unordered — no index, no guaranteed order
#Hashable members only — same rule as dict keys

s = {1,2,3,4,5}
#s.add(4)            # add one
#s.update([5,6])     # add many (≈ extend)
#s.discard(99)       # remove if present — NO error if missing ✅
#s.remove(99)        # ❌ KeyError if missing
#s.pop()             # removes an ARBITRARY element (not "last")
#s.clear()

#a = {1,2,3,4}
#b = {3,4,5,6}
#
#a | b   → {1,2,3,4,5,6}    # union            — in either
#a & b   → {3,4}            # intersection     — in both
#a - b   → {1,2}            # difference       — in a, not b
#a ^ b   → {1,2,5,6}        # symmetric diff   — in exactly one
