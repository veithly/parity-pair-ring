# Parity Pair Ring

Exact arithmetic in the subring of `Z × Z` whose coordinates have the
same parity. It also describes `Z[g]/(g²−1)` via evaluation at ±1.
This ring has zero divisors: a prime element need not be irreducible,
and an irreducible element need not be prime.

```python
from parity_pair_ring import Pair
p = Pair.from_coefficients(1, 1)
assert p.is_prime() and not p.is_irreducible()
assert Pair(4, 2).is_irreducible() and not Pair(4, 2).is_prime()
```

`Pair` gives integer arithmetic, units, divisibility, prime and
irreducible predicates, and checked nonunit factorization witnesses.
Coordinates are exact Python integers. The predicates use trial
division for integer primality, so the package is intended for
moderate-sized coefficients, not cryptographic primes.

Python 3.8+, standard library only. Run `python3 -B -m unittest -v`.
Tests independently enumerate small products, quotients, and
prime-ideal counterexamples.
