# Security review

## Overall assessment

**Not secure for real-world use.** This project is suitable only for learning finite-field curve arithmetic and tracing an example encryption/decryption flow.

## Findings

| Finding | Impact | Why it matters |
|---|---|---|
| Tiny field `p = 17` | Critical | The curve is trivial to enumerate. |
| Generator order `n = 19` | Critical | The private scalar can be recovered by checking at most 18 candidates. |
| Fixed private scalar `d = 7` | Critical | There is no secure private-key generation. |
| Fixed ephemeral scalar `k = 3` | Critical | The per-message scalar is predictable and reused in the published example. |
| Point-only message representation | High | Arbitrary text or files are not encoded/encrypted. |
| No authenticated encryption or KDF | High | The example does not provide a secure message-protection construction. |
| No protocol-level identity or key validation | High | There is no peer authentication or certificate/key trust model. |
| No ECDSA implementation | Informational | The theory section discusses signatures, but the code does not create or verify signatures. |

## What was improved in this educational reference package

The transcribed example is organized into functions and includes checks that input points lie on the selected toy curve, scalar-range checks, and automated tests for the known output. These improvements help demonstrate correctness of the small example; they do not make the cryptographic parameters secure.

## Recommendation

Use a well-reviewed cryptographic library and standardized protocols for any real application. Do not extend this toy code into a production encryption tool.
