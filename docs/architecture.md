# Architecture and mathematical model

## Curve parameters

The educational example uses the short-Weierstrass curve:

`y² = x³ + ax + b (mod p)`

with `p = 17`, `a = 2`, `b = 2`, and generator `G = (5, 1)`. Direct enumeration of the generated subgroup gives `19G = O`, so the generator order is 19. These parameters are intentionally far too small for security.

## Group operations

- `point_add(P, Q)` implements the chord-and-tangent group law.
- `point_neg(P)` computes the additive inverse `(x, -y mod p)`.
- `scalar_mult(k, P)` uses the double-and-add method.
- `None` represents the point at infinity, the group identity.

## Key and encryption demonstration

The demonstration uses private scalar `d = 7` and derives `Q = dG`.

For a message already encoded as a curve point `M`, and a teaching scalar `k = 3`:

1. `R = kG`
2. `S = kQ`
3. `C = M + S`

The recipient calculates `S' = dR`. Since `dR = d(kG) = k(dG) = kQ`, the recipient obtains the same shared point and recovers `M = C - S'`.

This is a small EC-ElGamal-style point-encryption demonstration. It is not ECIES: no KDF or symmetric authenticated-encryption layer is present.
