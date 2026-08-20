from math import isclose
import math
import statistics as st
from decimal import Decimal  

num = 42 # int 
floatNum = 3.14 # float
complexNum = 2+3j #complex
flag = True #boolean
# print(complexNum)

# operators
# 7 / 2   → 3.5      # ALWAYS float, even 4/2 → 2.0
# 7 // 2  → 3        # floor division
# 7 % 2   → 1
# 7 ** 2  → 49       # power
# divmod(7, 2) → (3, 1)     # quotient AND remainder in one call

# Rounding 
# print(round(0.5))
# print(0.1+0.2)
# print(0.1+0.2==0.3)
# print(isclose(0.1 + 0.2, 0.3))
# print(Decimal(0.2)+Decimal(0.2)==3)

# literals
# print(1_00_000)
# print(0b1010)

# Math
# print(math.floor(2.5))
# print(math.sqrt(16))
# print(math.pi)
# print(math.e)

# # Logs & exponentials
# print(math.log(math.e)) #→ 1.0      # natural log by default
# print(math.log10(1000)) #→ 3.0
# print(math.log2(8)) #→ 3.0
# print(math.exp(1)) #→ 2.718...

# print(math.factorial(5))
# print(math.perm(5,2))

# print(math.isnan(float('nan')))
# print(float('nan') == float('nan'))

# python builtin
# print(sum([1,2,3,4]))
# print(min([1,2,3]))
# print(max([10, 20, 42]))
# print(abs(-5))
# print(round(3.2334,2))
# print(pow(2,10))
# print(pow(2, 10, 1000))

# print(f"{1234.5678:.2f}")  #→ '1234.57'
# print(f"{18:.2%}")  # → '25.6%'      # percent formatting ⭐
# print(f"{255:b}")  #→ '11111111'   # binary
# print(f"{255:x}")  #→ 'ff'         # hex
# print(f"{1e6:.2e}")  #→ '1.00e+06'   # scientific
# print(f"{1234567:,}")  #→ '1,234,567'  # thousands
