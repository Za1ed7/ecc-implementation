# ECC Implementation

[![Tests](https://github.com/Za1ed7/ecc-implementation/actions/workflows/tests.yml/badge.svg)](https://github.com/Za1ed7/ecc-implementation/actions/workflows/tests.yml)
![CI Python](https://img.shields.io/badge/CI%20Python-3.12-blue?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/Za1ed7/ecc-implementation?label=license)](https://github.com/Za1ed7/ecc-implementation/blob/main/LICENSE)

**Author:** `Za1ed7`
**Project type:** Educational elliptic-curve cryptography demonstrator
**Language:** Python
**Dependencies:** Python standard library only

## Overview

This project demonstrates elliptic-curve point arithmetic over a deliberately tiny finite field and a simple EC-ElGamal-style point-encryption example. It is based on the parameters and executable example in the supplied practice report's Appendix A.

The curve is:

```text
y² = x³ + 2x + 2 (mod 17)
G = (5, 1)
order(G) = 19
```

The example uses the fixed teaching values `d = 7`, `k = 3`, and message point `M = (10, 6)`. The verified output is:

```text
Public point Q:       (0, 6)
R = kG:                (10, 6)
C = M + kQ:            (9, 16)
Recovered point:       (10, 6)
```

## Run

Python 3.8 or newer is required.

```bash
python -m src.ecc_demo
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## What the code demonstrates

- Checking whether a point lies on the selected curve.
- Point addition and point negation.
- Scalar multiplication using double-and-add.
- Deriving a public point `Q = dG` from a private scalar.
- Toy EC-ElGamal-style encryption: `R = kG`, `C = M + kQ`.
- Decryption: `M = C - dR`.

## Important security limitations

**This is an educational example only. It must not be used to protect real information.** The field modulus is only 17 and the generator has order 19, so the private scalar can be recovered by trivial exhaustive search. The private scalar and ephemeral scalar are fixed constants, not securely generated values. The message is already represented as a curve point; there is no byte/text encoding, key derivation, authenticated symmetric encryption, or secure message format.

This project is not an implementation of ECIES, ECDH, or ECDSA. The report discusses those concepts, but the code in Appendix A implements only point arithmetic and a basic EC-ElGamal-style demonstration. The screenshots and technical discrepancies are discussed in `docs/source-review.md`.

## Repository structure

```text
src/       Python implementation
 tests/    Unit tests
 docs/     Architecture, source review, security notes and evidence
```

## Attribution

Project author: **Za1ed7**.
