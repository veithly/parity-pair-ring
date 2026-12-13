import unittest
from itertools import product
from parity_pair_ring import Pair


def grid(bound):
    return [Pair(a, b) for a, b in product(range(-bound, bound + 1), repeat=2)
            if (a - b) % 2 == 0]


class PairTests(unittest.TestCase):
    def test_coefficients_ring_law(self):
        for c, d, e, f in product(range(-4, 5), repeat=4):
            x, y = Pair.from_coefficients(c, d), Pair.from_coefficients(e, f)
            self.assertEqual(x.coefficients(), (c, d))
            self.assertEqual((x * y).coefficients(), (c*e+d*f, c*f+d*e))

    def test_divides_against_witnesses(self):
        elts = grid(6)
        for a in elts:
            products = {a * b for b in elts}
            for z in elts:
                self.assertEqual(a.divides(z), z in products)

    def test_factors_exhaustive(self):
        units = {(s,t) for s,t in product((-1,1),repeat=2)}
        nonunits = [p for p in grid(12) if (p.a,p.b) not in units]
        seen = {x * y for x,y in product(nonunits,repeat=2)}
        for target in grid(12):
            self.assertEqual(target.is_irreducible(), (target.a,target.b) not in units and target not in seen)
            witness = target.nonunit_factors()
            if witness is None:
                self.assertTrue(target.is_unit() or target.is_irreducible())
            else:
                x,y = witness
                self.assertEqual(x*y,target)
                self.assertNotIn((x.a,x.b), units)
                self.assertNotIn((y.a,y.b), units)

    def test_prime_product_criterion_small(self):
        g = grid(5)
        H = [(x,y,x*y) for x,y in product(g,repeat=2)]
        for a in grid(8):
            if a.is_unit() or a == Pair(0,0):
                self.assertFalse(a.is_prime())
                continue
            x = any(a.divides(z) and not a.divides(b) and not a.divides(c) for b,c,z in H)
            self.assertEqual(a.is_prime(), not x)

    def test_zero_divisor_contrast(self):
        self.assertTrue(Pair(2,0).is_prime())
        self.assertFalse(Pair(2,0).is_irreducible())
        self.assertFalse(Pair(-4,2).is_prime())
        self.assertTrue(Pair(-4,2).is_irreducible())
        self.assertEqual(Pair(2,0) * Pair(0,2),Pair(0,0))


if __name__ == "__main__":
    unittest.main()
