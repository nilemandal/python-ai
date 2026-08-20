tp = (1,2,3)
tp + (4, )
tp1 = tuple([1,2])
print(tp)
print(tp1)

a, b, c = (1,2,3)          #→ 1 2 3
x, *rest = (1,2,3,4)       #→ 1 [2,3,4]          # rest is a LIST
first, *mid, last = (1,2,3,4) #→ 1 [2,3] 4
(p, q), r = (1,2), 3       #→ 1 2 3              # nested
#i, j = j, i                                     # swap, no temp ⭐
