"""How many exact timestamps offset a coarse camera clock?"""
from fractions import Fraction as F

def moment(left, right, k):
    return (right**(k+1)-left**(k+1))/((right-left)*(k+1))

for k in range(9):
    null = moment(F(-1), F(1), k)
    left = moment(F(-1), F(0), k)
    right = moment(F(0), F(1), k)
    assert (left+right)/2 == null
print("Second moment", moment(F(-1), F(1), 2))
print("OK")
