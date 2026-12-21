"""Educational elliptic-curve ElGamal-style demo over a tiny finite field.

This implementation is intentionally NOT suitable for protecting real data.
It uses the small curve and fixed example values from the supplied report.
"""

from dataclasses import dataclass
from typing import Optional, Tuple

Point = Optional[Tuple[int, int]]  # None represents the point at infinity.


@dataclass(frozen=True)
class Curve:
    p: int
    a: int
    b: int
    generator: Tuple[int, int]
    order: int


# Parameters used in the report's Appendix A and its execution screenshot.
TOY_CURVE = Curve(p=17, a=2, b=2, generator=(5, 1), order=19)


def is_on_curve(point: Point, curve: Curve = TOY_CURVE) -> bool:
    """Return whether point belongs to the curve; infinity is the identity."""
    if point is None:
        return True
    if not isinstance(point, tuple) or len(point) != 2:
        return False
    x, y = point
    if not isinstance(x, int) or not isinstance(y, int):
        return False
    if not (0 <= x < curve.p and 0 <= y < curve.p):
        return False
    return (y * y - (x * x * x + curve.a * x + curve.b)) % curve.p == 0


def point_neg(point: Point, curve: Curve = TOY_CURVE) -> Point:
    """Return the additive inverse of a curve point."""
    if point is None:
        return None
    if not is_on_curve(point, curve):
        raise ValueError("Point is not on the selected curve")
    x, y = point
    return x, (-y) % curve.p


def point_add(left: Point, right: Point, curve: Curve = TOY_CURVE) -> Point:
    """Add two points using the short-Weierstrass group law."""
    if not is_on_curve(left, curve) or not is_on_curve(right, curve):
        raise ValueError("Both input points must lie on the selected curve")
    if left is None:
        return right
    if right is None:
        return left

    x1, y1 = left
    x2, y2 = right
    p = curve.p

    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if left == right:
        denominator = (2 * y1) % p
        numerator = (3 * x1 * x1 + curve.a) % p
    else:
        denominator = (x2 - x1) % p
        numerator = (y2 - y1) % p

    # The denominator must be invertible in the finite field.
    try:
        slope = (numerator * pow(denominator, -1, p)) % p
    except ValueError as exc:
        raise ValueError("Point addition denominator has no inverse") from exc

    x3 = (slope * slope - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    result = (x3, y3)
    if not is_on_curve(result, curve):
        raise ArithmeticError("Point addition produced an invalid curve point")
    return result


def scalar_mult(scalar: int, point: Point, curve: Curve = TOY_CURVE) -> Point:
    """Multiply a point by an integer using double-and-add."""
    if not isinstance(scalar, int):
        raise TypeError("Scalar must be an integer")
    if not is_on_curve(point, curve):
        raise ValueError("Point must lie on the selected curve")
    if scalar < 0:
        return scalar_mult(-scalar, point_neg(point, curve), curve)

    result: Point = None
    addend = point
    k = scalar
    while k:
        if k & 1:
            result = point_add(result, addend, curve)
        addend = point_add(addend, addend, curve)
        k >>= 1
    return result


def generate_public_key(private_key: int, curve: Curve = TOY_CURVE) -> Point:
    """Derive a public point from a private scalar in the toy subgroup."""
    if not isinstance(private_key, int) or not (1 <= private_key < curve.order):
        raise ValueError("Private scalar must be in the range 1..order-1")
    return scalar_mult(private_key, curve.generator, curve)


def encrypt_point(message: Point, public_key: Point, ephemeral_scalar: int,
                  curve: Curve = TOY_CURVE) -> Tuple[Point, Point]:
    """Toy EC-ElGamal encryption of a message that is already a curve point.

    Returns (R, C), where R = kG and C = M + kQ.
    """
    if not is_on_curve(message, curve) or message is None:
        raise ValueError("Message must be a finite point on the selected curve")
    if not is_on_curve(public_key, curve) or public_key is None:
        raise ValueError("Public key must be a finite point on the selected curve")
    if not isinstance(ephemeral_scalar, int) or not (1 <= ephemeral_scalar < curve.order):
        raise ValueError("Ephemeral scalar must be in the range 1..order-1")

    r_point = scalar_mult(ephemeral_scalar, curve.generator, curve)
    shared_point = scalar_mult(ephemeral_scalar, public_key, curve)
    cipher_point = point_add(message, shared_point, curve)
    return r_point, cipher_point


def decrypt_point(private_key: int, r_point: Point, cipher_point: Point,
                  curve: Curve = TOY_CURVE) -> Point:
    """Recover the point M = C - dR from a toy EC-ElGamal ciphertext."""
    if not isinstance(private_key, int) or not (1 <= private_key < curve.order):
        raise ValueError("Private scalar must be in the range 1..order-1")
    if not is_on_curve(r_point, curve) or r_point is None:
        raise ValueError("R must be a finite point on the selected curve")
    if not is_on_curve(cipher_point, curve) or cipher_point is None:
        raise ValueError("Cipher point must be a finite point on the selected curve")

    shared_point = scalar_mult(private_key, r_point, curve)
    return point_add(cipher_point, point_neg(shared_point, curve), curve)


def run_demo() -> None:
    """Run the fixed example recorded in the source report's screenshot."""
    private_key = 7  # Fixed teaching example only; do not use in real systems.
    ephemeral_scalar = 3  # Fixed teaching example only; do not reuse in real systems.
    message = (10, 6)
    public_key = generate_public_key(private_key)
    r_point, cipher_point = encrypt_point(message, public_key, ephemeral_scalar)
    recovered = decrypt_point(private_key, r_point, cipher_point)

    print("Curve: y^2 = x^3 + 2x + 2 mod 17")
    print("Generator G:", TOY_CURVE.generator)
    print("Private scalar d:", private_key)
    print("Public point Q:", public_key)
    print("Message point M:", message)
    print("Encryption:")
    print("  Fixed teaching scalar k:", ephemeral_scalar)
    print("  R = kG:", r_point)
    print("  C = M + kQ:", cipher_point)
    print("Decryption:")
    print("  Recovered point:", recovered)


if __name__ == "__main__":
    run_demo()
