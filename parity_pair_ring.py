"""Exact arithmetic in {(a,b) in Z×Z : a and b have the same parity}."""

from dataclasses import dataclass


def _least_factor(n):
    if n < 2:
        raise ValueError("factorization expects a positive integer >= 2")
    if n % 2 == 0:
        return 2
    k = 3
    while k * k <= n:
        if n % k == 0:
            return k
        k += 2
    return n


def _prime_integer(n):
    return n >= 2 and _least_factor(n) == n


def _power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


@dataclass(frozen=True)
class Pair:
    """A pair in evaluation coordinates; all arithmetic is componentwise."""

    a: int
    b: int

    def __post_init__(self):
        if type(self.a) is not int or type(self.b) is not int:
            raise TypeError("coordinates must be integers")
        if (self.a - self.b) % 2:
            raise ValueError("coordinates must have the same parity")

    @classmethod
    def from_coefficients(cls, c, d):
        """Evaluate c + d*g at g = 1 and g = −1 (where g² = 1)."""
        return cls(c + d, c - d)

    def coefficients(self):
        return ((self.a + self.b) // 2, (self.a - self.b) // 2)

    def __add__(self, other):
        return Pair(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return Pair(-self.a, -self.b)

    def __mul__(self, other):
        return Pair(self.a * other.a, self.b * other.b)

    def is_unit(self):
        return abs(self.a) == abs(self.b) == 1

    def divides(self, target):
        """Whether there is a same-parity quotient target / self."""
        if self.a == 0 or self.b == 0:
            return all(t == 0 if s == 0 else t % s == 0
                       for s, t in ((self.a, target.a), (self.b, target.b)))
        qa, ra = divmod(target.a, self.a)
        qb, rb = divmod(target.b, self.b)
        return ra == rb == 0 and (qa - qb) % 2 == 0

    def is_prime(self):
        """The nonzero nonunit generates a prime ideal."""
        a, b = abs(self.a), abs(self.b)
        if a % 2:
            return (a == 1 and _prime_integer(b)) or (b == 1 and _prime_integer(a))
        return (a, b) in ((0, 2), (2, 0))

    def is_irreducible(self):
        """The nonunit has no product decomposition into two nonunits."""
        a, b = abs(self.a), abs(self.b)
        if a % 2:
            return (a == 1 and _prime_integer(b)) or (b == 1 and _prime_integer(a))
        return _power_of_two(a) and _power_of_two(b) and min(a, b) == 2

    def nonunit_factors(self):
        """A checked product witness, or None for units and irreducibles."""
        a, b = self.a, self.b
        aa, bb = abs(a), abs(b)
        if self.is_unit() or self.is_irreducible():
            return None
        if a % 2:
            if aa > 1 and bb > 1:
                parts = Pair(a, 1), Pair(1, b)
            elif aa > 1:
                q = _least_factor(aa)
                parts = Pair(q, 1), Pair(a // q, b)
            else:
                q = _least_factor(bb)
                parts = Pair(1, q), Pair(a, b // q)
        elif a == 0:
            parts = Pair(3, 1), self
        elif b == 0:
            parts = Pair(1, 3), self
        elif a % 4 == b % 4 == 0:
            parts = Pair(2, 2), Pair(a // 2, b // 2)
        else:
            odd_a = aa // (aa & -aa)
            odd_b = bb // (bb & -bb)
            if odd_a > 1:
                q = _least_factor(odd_a)
                parts = Pair(q, 1), Pair(a // q, b)
            else:
                q = _least_factor(odd_b)
                parts = Pair(1, q), Pair(a, b // q)
        x, y = parts
        if x.is_unit() or y.is_unit() or x * y != self:
            raise ArithmeticError("invalid factor witness")
        return parts
