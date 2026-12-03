# Distinct prime substrings in decimal integers

**Yusuke Saito** · 4 December 2026 · Research note, not peer reviewed  
[Paper (PDF)](paper/main.pdf) · [日本語解説](README.ja.md) · [Counterexample](witness.txt)

**One 162-digit integer contains exactly 973 distinct primes as contiguous substrings.** Since $6\cdot162=972$, it refutes the bound $F(n)<6n$ proposed by Farideh Firoozbakht in conjecture (II) of Carlos Rivera’s Puzzle 265. Here $F(n)$ is the maximum count over all $n$-digit integers. For example, the prime values in 137 are 3, 7, 13, 37 and 137. [Original conjecture](https://primepuzzles.net/puzzles/puzz_265.htm) · [Related OEIS entry](https://oeis.org/A093301)

Read the following three lines as one integer.

```text
797193373973331319117993919397939399779333999377933333
311939173919111973799371991113177773133799999373319931
999139333979111737197777139313313779777197713197919971
```

The search extended digit strings using 1, 3, 7 and 9 and favored extensions containing many distinct probable primes. The final verification enumerates all 12,759 distinct substring values. It checks a primality certificate for each of the 973 primes, and proves each remaining value composite or equal to 1. An independent PARI/GP enumeration gives the same exact count. This supplies a lower bound $F(162)\ge973$. The minimum length of a counterexample and the exact value of $F(162)$ were not determined.

## Growth with the number of digits

Let $D_n$ be the number of distinct prime substrings of $n$ independent uniform decimal digits, allowing the first digit to be zero. The paper proves

$$
\mathbb{E}D_n\sim \frac{9}{10\log 10}\,n\log n .
$$

The prime number theorem gives an asymptotic probability of $9/(10k\log 10)$ for a block of length $k$ to be the usual decimal representation of a prime. The chance that two specified blocks of length $k$ match is exactly $10^{-k}$ even when they overlap. These facts allow repeated appearances to be removed from the expected count. Prefixing a random word with 1 produces a genuine decimal integer. It follows that $F(n)/n$ tends to infinity. Section 3 also proves by explicit prime-counting bounds that some billion-digit integer exceeds six billion distinct prime substrings.

## Verification

With PARI/GP installed, run `gp -fq verify.gp` in this directory to enumerate the intervals and prove the exact count. Run `python3 verify_bounds.py` to check the rational constants in the billion-digit argument.

To verify the supplied primality certificates, use Python 3, a C compiler, GMP development headers, and the upstream standalone `vcert`. The following commands build the pinned version on Linux and run the checker.

```sh
curl -fsSLo /tmp/vcert.c https://raw.githubusercontent.com/danaj/Math-Prime-Util-GMP/5527e6ac2dedd089265010af65c198533b99a306/examples/vcert.c
echo '9b82966735fa7d700f323eebbcdab2b3da110b122b0ea9205bc3edf6d82a16b2  /tmp/vcert.c' | sha256sum -c -
cc -O2 /tmp/vcert.c -lgmp -lm -o /tmp/vcert
python3 verify_certificates.py --vcert /tmp/vcert
```

The certificate check runs offline once the verifier is built. The certificates were generated with Dana Jacobsen’s Math::Prime::Util::GMP. The Python driver also checks that every certified integer occurs in the witness and proves compositeness of all other values greater than 1. [Certificate archive](certificates.txt.xz) · [Verification code](verify_certificates.py) · [LaTeX source](paper/main.tex)

Code uses the MIT License. The manuscript and expository text use CC BY 4.0. [Code license](LICENSE) · [Document license](LICENSE-docs)
