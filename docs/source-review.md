# Source review and consistency notes

This package was prepared from the user-provided 22-page practice report. The code listing in Appendix A (report pages 20–21) and the execution screenshot (report page 17 in the document's printed pagination; PDF page 18) were used as the basis for the runnable example. Names and personal details from the report's title pages, supervision fields, and institutional paperwork were not copied into this repository. The sole project attribution is `Za1ed7`.

## What the appendix code actually implements

The appendix defines `p = 17`, `a = 2`, `b = 2`, and `G = (5, 1)`. It implements curve membership, point addition, scalar multiplication, public-point derivation, and a point-based EC-ElGamal-style encryption/decryption example. It does not implement ECDSA signatures, ECDH as a separate protocol, or ECIES with symmetric authenticated encryption.

## Verified arithmetic

Using the Appendix A parameters:

- `7G = (0, 6)` (the public point for `d = 7`).
- `3G = (10, 6)` (the ephemeral point for `k = 3`).
- `3(7G) = (6, 3)` (the shared point).
- For `M = (10, 6)`, `C = M + 3Q = (9, 16)`.
- Decryption returns `(10, 6)`.

The repository's test suite verifies these results.

## Discrepancies in the report

- In the narrative example on report page 16 (PDF page 17), the public point is stated as `(6, 3)`. The appendix code computes `(0, 6)` for `7G`, and the execution screenshot also displays `(0, 6)`. `(6, 3)` is `2G` for these parameters.
- The narrative encryption arithmetic on the same page gives a ciphertext `(0, 6)`. The appendix code and execution screenshot produce `(9, 16)` for the stated values.
- The report's section describing RSA key generation and RSA equations is mislabeled as part of the practical ECC implementation. Those RSA steps are not part of this ECC code and are not reproduced here.
- The report's flowchart illustrates generation and exchange of public keys followed by a shared-secret calculation (an ECDH-style flow). The appendix program instead performs a point-based EC-ElGamal-style encryption example. The diagram and the code therefore illustrate related but different ECC uses.
- The text discusses digital signatures, but the attached code does not implement signature generation or verification.

## Scope

This package preserves the behavior of the appendix example while making its functions testable and documenting the discrepancies. It does not claim that the original report was internally consistent or that the example is secure.
