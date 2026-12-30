"""Arithmetic checks for general.tex. This is not a Lean proof.

Run with Python 3.10+ and no dependencies. All bounds below use rationals.
We also enumerate vertices of the indicated low-dimensional polytopes.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil

CHECKS = 0


def require(condition, label):
    global CHECKS
    if not condition:
        raise ArithmeticError(label)
    CHECKS += 1


def dot(row, v):
    return sum(a * b for a, b in zip(row, v, strict=True))


def solve(active):
    n = len(active)
    a = [list(map(Q, row + (b,))) for row, b in active]
    for i in range(n):
        k = next((h for h in range(i, n) if a[h][i]), None)
        if k is None:
            return None
        a[i], a[k] = a[k], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for j in range(n):
            if i != j and a[j][i]:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


def vertices(inequalities):
    n = len(inequalities[0][0])
    rows = list(inequalities)
    for i in range(n):
        rows.append((tuple(-int(i == j) for j in range(n)), 0))
    points = set()
    for active in combinations(rows, n):
        v = solve(active)
        if v is not None and all(dot(row, v) <= b for row, b in rows):
            points.add(v)
    if not points:
        raise ArithmeticError("empty polytope")
    return points


def check_potential():
    # Delta=1, s=0 for these affine terms. The other ray is direct.
    # Variables are x1,x2,x3,theta. The constraints theta<=p,
    # 2(p+theta)<=1 and signs of p+theta-2xi cover all branches.
    cnt = 0
    for signs in product([-1, 1], repeat=3):
        rows = [((-1, -1, -1, 1), 0), ((2, 2, 2, 2), 1)]
        for i, h in enumerate(signs):
            rows.append((tuple(h * (1 - 2 * int(i == j)) for j in range(4)), 0))
        for x1, x2, x3, theta in vertices(rows):
            cnt += 1
            X = (x1, x2, x3)
            p = sum(X)
            B = [max(0, p + theta - 2 * x) for x in X]
            w = 1 + theta - p
            D = [w + 2 * x - b for x, b in zip(X, B)]
            V = [1 + Q('4.01') * x - Q('1.99') * b for x, b in zip(X, B)]
            require(sum(B) >= p+3*theta, "penalty")
            require(4*sum(D)+sum(V)+Q("3.01")*p <= 15, "signed sum")
            require(3+p-2*sum(B) <= 3, "triple intersection")
            for i,j,k in [(0,1,2),(0,2,1),(1,2,0)]:
                require(B[i]+B[j] >= 2*(theta+X[k]), "two penalties")
                cost = 2+X[i]+X[j]-2*B[i]-2*B[j]+D[k]
                require(cost <= 3, "chosen third list")
    print("Potential vertices incl. repetitions", cnt)


def check_constants():
    require(Q(3903,1297)<Q("3.01"), "initial correction")
    require(Q(3900,1283)<Q("3.04"), "filtered energy")
    require(2*(1-Q(1,649))>=Q("1.99"), "score lower bound")
    require(6*1300-75>5*1300+3, "witness count")
    for z,b in enumerate(["15.1","16.11","17.2"]):
        require((15+z+Q(18,1297))/(1-Q(7,1297))<=Q(b), "Delta coefficient")
    require(Q("24.06")/(1-Q(7,1297))<=Q("24.2"), "s coefficient")
    for a,b,l in product(range(2),repeat=3):
        if a+l<=1:
            val = 7+3*l+max(a,b)+Q("4.02")*a+Q(".02")*b
            require(val<=Q("12.04"), "positive deficit")
    require(4+5+1+1+Q("2.02")*2+2<=Q("17.04"), "low")
    require(5+5+2+Q("2.02")*3<=Q("18.06"), "high")
    for delta in range(1,11):
        for eta in range(1,delta+1):
            for v in range(1,eta+1):
                for y in range(eta-delta,eta+1):
                    # y = size of R* cap H' minus t. H,H' share <= v points in R*.
                    g = min(delta,eta-y)
                    triple = 2*delta if y>=0 else delta
                    require(-eta+2*g+2*triple<=5*delta,"high union and triple")
    require(ceil(Q(1600*13002,8001))==2601, "old example")
    require(ceil(Q(1300*13002,6501))==2600, "new example")


def check_switch():
    require(Q(16*35+27*18,43)<=Q("24.33"), "three ordinary A")
    require(Q(16*24,43)<=Q("8.94"), "three ordinary Delta")
    require(Q(34*34,60)<=Q("19.27"), "one zero A")
    require(12*Q("13.04")+4*Q("12.04")==Q("204.64"), "ordinary costs")
    require(6*Q("31.10")+2*Q("30.10")==Q("246.8"), "mixed costs")
    for d,s in [(1,0),(0,1)]:
        e=3*d+2*s
        A=Q("15.1")*d+Q("24.2")*s
        B=Q("24.33")*A+Q("213.58")*d+Q("96.64")*s+17*e
        require(B<=633*d+720*s,"three ordinary")
        A=Q("16.11")*d+Q("24.2")*s
        B=Q("19.27")*A+Q("286.8")*d+Q("96.64")*s+17*e
        require(B<=649*d+598*s,"one zero")
        J=Q("31.2")*d+Q("26.2")*s
        r=J+Q("36.12")*d+Q("12.08")*s+e
        require(8*r+8*d+e<650,"at least two zeros")
    require(633*3+720-33<650*4, "s=1 and Delta>=3")
    require(Q("24.33")*54+Q("213.58")*2+Q("96.64")+17*6+1<1950,"Delta=2")
    worst=0
    for a in range(1,40):
        for b in range(a,40):
            for c in range(b,40-a-b):
                cost=max(35*(a+b)+24,
                         min(35*(a+b+c)-27*c+48,36*a+34*c+24))
                worst=max(worst,cost+12*19+4*18+9*3+1)
    require(worst==1294, "s=Delta=1")
    print("Half exchange threshold for s=Delta=1",worst,"<1300")


def check_geometry():
    counts = [0,0]
    # Compare the exact active padding losses for both orientations.
    for j in range(26):
        for a,p,w in product(range(j+1),repeat=3):
            q=j-p
            cp=p+min(q,w)
            cq=max(0,j-a-p)+min(p,w)
            require(max(cp,cq)<=j,"no extra loss")
            require(cq<=j-max(0,a-w), "second target")
            if p==0:
                require(cp<=j-max(0,a-w), "first target")
            counts[0]+=1
    # Allocation of reserved places of X for the two overflows.
    for t in range(1,26):
        for a,b,d in product(range(t+1), repeat=3):
            if a>b:
                continue
            q1=max(0,d-a)
            q2=min(d-q1,max(0,d-b))
            j1=d-q1+max(0,a+q1-d)
            j2=d-q2+max(0,b+q2-d)
            require(j1==a and j1+j2==max(a+b,d), "fitting")
            counts[1]+=1
    print("Padding and fitting profiles",counts)


def check_end():
    r=Q("81.25")
    R=r+Q("24.2")
    require(4*r+R<431<433,"exchange sizes")
    require(4*r+Q("31.2")<433,"adaptive slots")
    require(3+Q("31.2")+1+2*r+Q("2.5")<250,"exterior")
    require(2*Q("31.2")+8+1+Q("2.5")<=74,"inside U")
    require(Q(2,3)+R/2+1+2*r<218, "third edge slots")
    require((Q(1300,3)-218-74)**2>Q("3.01")*4150, "third edge")
    require(Q("4.5")*Q("70.32")+Q("3.25")*Q("31.2")+12<=Q("429.84"),"zeros")
    require(Q(9,16)*650==Q("365.625"),"final normalization")
    for d,s in [(1,0),(0,1)]:
        J=Q("22.11")*d+Q("26.2")*s
        require(Q("2.25")*J+12*d+5*s<=64,"no gap")
        J=Q("16.666")*d+Q("16.52")*s
        require(Q("3.25")*J+12*d+5*s<=Q("66.2"),"one zero with gap")
        A=Q("15.1")*d+Q("24.2")*s
        cost=Q("2.625")*A+Q("2.6875")*(3*d+2*s)+Q("13.25")*d+5*s
        require(cost<=Q("60.95")*d+Q("73.91")*s,"positive deficits with gap")
    require(Q("60.95")+Q("73.91")-5<2*Q("67.375"), "s=1, Delta>=1")



def check_nested_exchanges():
    # Blocks X,Y,Z and their common exterior are disjoint bit regions.
    # Enumerate both arbitrary nested arguments and arbitrary completions.
    count = 0
    for t in (1, 2, 3):
        X = (1 << t)-1
        Y = X << t
        Z = Y << t
        exterior = Z << t
        sets = {}
        def split(bits):
            for size in range(t+1):
                sets[bits, size] = [sum(q) for q in combinations(
                    [1 << i for i in range(4*t) if (1 << i) & bits], size)]
        for region in [X,Y,Z,X|Y,Y|exterior,Z|exterior]:
            split(region)
        for b in range(t+1):
            for bp in range(b,t+1):
                for I,Ip in product(sets[X,b],sets[X,bp]):
                    if I & ~Ip:
                        continue
                    for J,N in product(sets[Y,b],sets[Z,bp]):
                        for L,Lp in product(sets[Z|exterior,t],sets[Y|exterior,t]):
                            D,E = Z & ~L, Y & ~Lp
                            p = ((X & ~I) | J | L)
                            q = (Ip | (Z & ~N) | Lp)
                            lhs = (J&E).bit_count()-(N&D).bit_count()
                            lhs += D.bit_count()-(L&Lp&exterior).bit_count()
                            require(t-(p&q).bit_count()==lhs,"nested exchange")
                            count += 1
    print("Nested exchanges",count)


if __name__=="__main__":
    check_potential()
    check_constants()
    check_switch()
    check_geometry()
    check_end()
    check_nested_exchanges()
    print("PASS", CHECKS, "exact arithmetic and finite geometry checks")
