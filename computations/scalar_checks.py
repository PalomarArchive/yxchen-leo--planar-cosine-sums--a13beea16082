"""Exact endpoint and coefficient checks for the manuscript.

Run with Python 3.10+ without -O. This file is auxiliary to the text.
The Lean formalization does not use these calculations.
"""
from fractions import Fraction as F
from math import factorial
from itertools import product
from polynomials import A, D, G, H, L, h, positive, q, x

if not __debug__:
    raise RuntimeError("Run without -O so that all assertions are checked.")


def decimal(s):
    return F(str(s))


def quadratic_test(poly, left, right, cap=0):
    assert len(poly) == 3 and poly[2] >= 0
    assert poly(left) < cap and poly(right) < cap
    print("  quadratic endpoint gaps", cap-poly(left), cap-poly(right))


def taylor(parity, n):
    return sum((-1)**j * F(19,10)**(2*j+parity)/factorial(2*j+parity)
               for j in range((n-parity)//2+1))


def check():
    # Sections 1 and 6. Main data in the order used in the table.
    poly = [q, D, h, A-G*h+x*H, F(9,4)-F(11,20)*(1+x)-(F(5,2)-x)*q]
    assert [positive(p) for p in poly] == [622878,3930,72,6306,12687]
    assert F(-5,2) < G.d()(F(5,2)) < 0
    assert F(4,3)-A[0]-F(2,3)*A[2] == F(797,1000)
    assert positive(L,0,1,1) == 2099342
    assert F(62,135) > F(9,20)
    print("PASS polynomial bounds, contact slope and moment threshold")

    # Section 3. The short vectors in the triangular lattice.
    # m^2-mn+n^2 <=4 gives |m|,|n| <= 2 by completing squares.
    small = {(i,j) for i,j in product(range(-2,3),repeat=2)
             if 0 < i*i-i*j+j*j <= 4}
    expected = set()
    for v in [(1,0),(1,-1),(2,0)]:
        for _ in range(6):
            expected.add(v)
            i,j = v
            v = i-j,i
    assert small == expected and len(small)==18
    print("PASS lattice shells")

    # Sections 3 and 6. No binary floating point is used for trigonometry.
    c0,c1,s0,s1 = map(decimal,["-0.32330","-0.32328","0.94629","0.94631"])
    assert c0 < taylor(0,10) < taylor(0,12) < c1
    assert s0 < taylor(1,11) < taylor(1,13) < s1
    lo,hi = map(decimal,["1.73205","1.73206"])
    assert lo**2 < 3 < hi**2
    X0,X1,Y0,Y1 = map(decimal,["-1.4376","-1.4374","2.5044","2.5047"])
    for c,s in product((c0,c1),(s0,s1)):
        assert X0 < 2*c*c-1+2*c < X1
        assert Y0 < 2*s*(1-c) < Y1
    # X'(c)=4c+2>0 on [c0,c1], so endpoint bounds suffice.
    assert 4*c0+2>0
    for X,Y,r in product((X0,X1),(Y0,Y1),(lo,hi)):
        assert F(193,200) < (X+r*Y)/3 < 1
        assert F(83,50) < (Y-r*X)/3 < lo
    assert F(2,5)*(F(193,200)+lo*F(83,50)) > F(4,3)
    assert F(13,60) < F(3,5)**2
    print("PASS three-displacement estimates")

    # Section 5. Verify all finite endpoint reductions.
    left,mid = F(4,5),F(19,20)
    assert F(11,20)/left+F(9,20)*left == F(419,400)
    assert (F(11,8)+F(8,11))/2 > F(419,400)
    assert F(3,2)*F(419,400)<F(63,40)
    for a in [F(1),F(11,8)]:
        rad=F(9,5)*(3-a*a)-F(4,5)*(F(45,16)-a)**2
        assert rad > (F(63,40)-F(4,5)*a)**2
    def gap(p):
        return (1-p)*(1-F(193,200)*p)-F(13,60)*(1-x*x)
    quadratic_test(gap(F(15,16)*x),left,mid)
    assert 1-F(1,4)**2/2 > (F(73,100)+F(1,4))**2
    assert F(73,100)**2/2/(1+F(73,400)) > F(1,5)
    assert 6-F(9,4)*(1+mid)<F(81,50)
    assert F(13,60)*(1+mid)>F(81,50)*(F(7,200)+F(81,50)*(1-mid))
    print("PASS large-class estimates")

    # Section 6. The chord bound and the final convex quadratic.
    t = F(2,3)
    def score(y,ell):
        return F(2,3)*y**2+F(4,9)*y*(F(7,3)-y)*ell
    assert score(t,1)==score(left,t)==F(64,81)<F(795,1000)<F(797,1000)
    assert ((3*F(11,12)**2-1)/2)**3 < t**2
    line=F(33,100)+F(101,200)*x
    assert line(t)==t and line(left)==F(367,500)
    quadratic_test(gap(line),t,left)
    bound=F(2,3)*x**2+F(4,9)*(F(7,3)-x)*(4*line-3*x)
    quadratic_test(bound,t,left,F(795,1000))
    print("PASS moment comparison")


if __name__ == "__main__":
    check()
