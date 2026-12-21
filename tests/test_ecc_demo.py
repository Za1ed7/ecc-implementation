import unittest

from src.ecc_demo import (
    TOY_CURVE,
    decrypt_point,
    encrypt_point,
    generate_public_key,
    is_on_curve,
    point_add,
    point_neg,
    scalar_mult,
)


class ECCDemoTests(unittest.TestCase):
    def test_curve_parameters_and_generator(self):
        self.assertTrue(is_on_curve(TOY_CURVE.generator))
        self.assertIsNone(scalar_mult(TOY_CURVE.order, TOY_CURVE.generator))

    def test_known_public_and_ephemeral_points(self):
        self.assertEqual(generate_public_key(7), (0, 6))
        self.assertEqual(scalar_mult(3, TOY_CURVE.generator), (10, 6))

    def test_point_inverse(self):
        point = (5, 1)
        self.assertIsNone(point_add(point, point_neg(point)))

    def test_toy_encryption_round_trip(self):
        message = (10, 6)
        public_key = generate_public_key(7)
        r_point, cipher_point = encrypt_point(message, public_key, 3)
        self.assertEqual(r_point, (10, 6))
        self.assertEqual(cipher_point, (9, 16))
        self.assertEqual(decrypt_point(7, r_point, cipher_point), message)

    def test_rejects_points_outside_curve(self):
        with self.assertRaises(ValueError):
            point_add((1, 1), TOY_CURVE.generator)

    def test_rejects_invalid_scalars(self):
        with self.assertRaises(ValueError):
            generate_public_key(0)
        with self.assertRaises(ValueError):
            encrypt_point((10, 6), generate_public_key(7), 19)


if __name__ == "__main__":
    unittest.main()
