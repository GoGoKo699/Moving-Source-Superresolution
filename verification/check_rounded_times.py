from math import expm1
for m in [1,3,50]:
    small=[-0.5+(i+.5)/m for i in range(m)]
    null=[-1+(i+.5)/m for i in range(2*m)]
    pair=sorted(x+y for x in small for y in (-.5,.5))
    assert max(abs(a-b) for a,b in zip(null,pair))<1e-14
for r in [.001,.1,1]:
    assert -.5*expm1(-(r/16)**2/4)<r*r/100
    assert -.25*expm1(-(15*r/16)**2/4)>r*r/40
print('Two mixture grids agree and split-event bounds hold')
