"""An exact sufficient test for ambiguity of six integer local settings.

Run without arguments for seven deletion certificates. Pass one JSON file
containing a 6 x 3 x 3 array of integers to try all ordered choices.
An inconclusive result does not certify identification.
"""
from itertools import permutations, combinations
import json
import sys


class Singular(Exception):
    pass


def sign(x):
    return int(x > 0) - int(x < 0)


class Quad:
    """a+b sqrt(D), fixed positive D throughout a single degree."""
    def __init__(self, a, b=0):
        self.a, self.b = a, b

    def __add__(self, other):
        if isinstance(other, int):
            return Quad(self.a+other, self.b)
        return Quad(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            return Quad(self.a*other, self.b*other)
        return Quad(self.a*other.a+self.b*other.b*self.D,
                    self.a*other.b+self.b*other.a)

    __rmul__ = __mul__

    def sign(self):
        a,b = self.a,self.b
        if a*b >= 0:
            return sign(a+b)
        return sign(a)*sign(a*a-b*b*self.D)


def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def frame(a):
    x = cross(a, [1,0,0] if a[1] or a[2] else [0,1,0])
    return x, cross(a,x), dot(a,a)


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def minor(L, cols):
    a,b,c,d = cols
    def m(i,j,r):
        return L[r][i]*L[r+1][j]-L[r][j]*L[r+1][i]
    return (m(a,b,0)*m(c,d,2)-m(a,c,0)*m(b,d,2)+m(a,d,0)*m(b,c,2)
            +m(b,c,0)*m(a,d,2)-m(b,d,0)*m(a,c,2)+m(c,d,0)*m(a,b,2))


def plane(L):
    def biv(i,j):
        if i==j:
            return Quad(0)
        if i>j:
            return -biv(j,i)
        return (-1)**(i+j+1)*minor(L,[k for k in range(6) if k not in (i,j)])
    for i,j in combinations(range(6),2):
        orientation = biv(i,j).sign()
        if orientation:
            u = [biv(k,j) for k in range(6)]
            v = [-biv(k,i) for k in range(6)]
            if any(dot(row,z).sign() for row in L for z in (u,v)):
                raise ArithmeticError("kernel")
            return u,v,orientation
    raise Singular


def degree(rows,h,k,p,q,eps):
    r = 3-p-q
    x,y,P = frame(rows[h][p])
    z,w,Q = frame(rows[k][q])
    Quad.D = P*Q
    L = []
    for i,row in enumerate(rows):
        if i in (h,k):
            continue
        a,b = dot(row[p],x),dot(row[p],y)
        c,d = dot(row[q],z),eps*dot(row[q],w)
        real,imag = Quad(a*c*P*Q,-b*d),Quad(-b*c*P*Q,-a*d*P)
        L.append([e*t for e in (real,imag) for t in row[r]])
    u,v,ori = plane(L)

    def bil(u,v):
        return (dot(u[:3],v[:3])-P*dot(u[3:],v[3:]),
                dot(u[:3],v[3:])+dot(u[3:],v[:3]))
    A,B = bil(u,u),bil(v,v)
    O = [a+b for a,b in zip(A,B)]
    D = [a-b for a,b in zip(A,B)]
    E = [2*x for x in bil(u,v)]
    delta = det(D,E)
    j,h0 = det(O,E),det(D,O)
    test = (delta*delta-j*j-h0*h0).sign()
    if not delta.sign() or not test:
        raise Singular
    return ori*delta.sign() if test>0 else 0


def witness(rows):
    if (len(rows)!=6 or any(len(row)!=3 or any(
            len(a)!=3 or not any(a) or any(type(t)!=int for t in a)
            for a in row) for row in rows)):
        raise ValueError("six triples of nonzero integer axes required")
    for h,k in permutations(range(6),2):
        for p in range(3):
            try:
                ds=[degree(rows,h,k,p,q,e) for q in range(3) if q!=p for e in (1,-1)]
            except Singular:
                continue
            if sum(ds):
                return h,k,p,ds
    return None


def example():
    triples=(((3,-1,3),(0,-3,1),(-2,-2,-1)),((1,2,0),(-2,3,-3),(-3,-1,-2)))
    return [t[-s:]+t[:-s] for t in triples for s in range(3)] + [((-2,1,2),)*3]


if __name__=="__main__":
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f:
            print(witness(json.load(f)) or "inconclusive")
    else:
        rows=example()
        for i in range(7):
            result=witness(rows[:i]+rows[i+1:])
            if not result:
                raise ArithmeticError(i)
            print(i,*result)
