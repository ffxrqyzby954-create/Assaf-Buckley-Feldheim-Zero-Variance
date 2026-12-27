"""Finite algebraic checks, not a verification of the limiting argument."""
from math import pi,cos,sin,asin,sqrt
from random import Random
rng=Random(33612)
def phi(u):
    return sqrt(1-u*u)+u*asin(u)
for _ in range(50000):
    x=rng.uniform(-.99,.99)
    y=sqrt(1-x*x)*rng.uniform(-.99,.99)
    u=rng.uniform(-.99,.99)
    d=1-x*x
    b=d-y*y
    z=-(u*b+x*y*y)/d
    gp=-y*y/d-(z*d+x*y*y)*asin(x)/d**1.5
    h=b/d**1.5*(phi(u)-phi(x)-(u-x)*asin(x))
    assert abs((b/d**1.5*phi(u)-1)-(gp+h))<1e-11
    assert h>=-1e-12
    assert abs((u-x)*b+(z+x)*d)<1e-12
print('50000 tangent and remainder checks')
for j in range(99):
    a=j/100
    for k in range(50):
        x=a*cos(k*pi/25)
        y=-a*sin(k*pi/25)
        d=1-x*x
        b=d-y*y
        assert abs(sqrt(d)/b*.5/sqrt(1-x*x)-.5/(1-a*a))<1e-11
        assert abs((1-a)**2/(1-a*a)-(1-a)/(1+a))<1e-11
print('4950 critical-frequency checks')
for _ in range(50):
    vals=[rng.uniform(-3,3) for _ in range(5)]
    T=rng.uniform(1,15)
    signed=[(v,(1-v*v)/10) for t in vals for v in (t,-t)]
    kernel=lambda u:T if u==0 else T*(sin(u*T/2)/(u*T/2))**2
    exact=sum(a*b*kernel(x-y) for x,a in signed for y,b in signed)
    # Composite Simpson rule, using symmetry of the signed measure.
    n=2000
    val=lambda t:(1-t/T)*sum(a*cos(t*x) for x,a in signed)**2
    integ=2*T/(3*n)*(val(0)+sum((4 if i%2 else 2)*val(T*i/n) for i in range(1,n)))
    assert abs(exact-integ)<1.e-6*max(1,abs(exact))
print('50 triangular kernel checks')
