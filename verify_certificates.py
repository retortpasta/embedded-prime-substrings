"""Verify the complete prime-substring census offline with the standalone vcert checker and Python 3."""

import argparse
from collections import Counter
import lzma
from pathlib import Path
import re
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
HEADER = "[MPU - Primality Certificate]\n"
PREAMBLE = re.compile(r"Version 1\.0\n\nProof for:\nN ([1-9][0-9]*)\n\n")


def read_certificates():
    with lzma.open(ROOT / "certificates.txt.xz", "rt", encoding="ascii") as file:
        prefix, *blocks = file.read().split(HEADER)
    if prefix or not blocks:
        raise ValueError("Malformed certificate collection")
    certs = {}
    for block in blocks:
        match = PREAMBLE.match(block)
        if match is None:
            raise ValueError("Certificate is missing the prime to be proved")
        p = int(match[1])
        if p in certs:
            raise ValueError(f"Duplicate proof for {p}")
        certs[p] = HEADER + block
    return certs


def is_certifiably_nonprime(n):
    if n < 2:
        return True
    # Finding a factor or a strong compositeness witness rules out primality
    # at every size. No upper bound on Miller–Rabin pseudoprimes is assumed.
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == base:
            return False
        if n % base == 0:
            return True
        x = pow(base, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vcert", type=Path, help="path to the upstream vcert executable (default: vcert on PATH)")
    args = parser.parse_args()
    digits = (ROOT / "witness.txt").read_text(encoding="ascii").strip()
    if not re.fullmatch(r"[1-9][0-9]*", digits):
        raise ValueError("Expected one canonical decimal integer")
    values = {int(digits[i:j]) for j in range(1, len(digits) + 1) for i in range(j)}
    certs = read_certificates()
    if not certs.keys() <= values:
        raise ValueError("A certificate's subject does not occur in the witness")
    for n in values - certs.keys():
        if not is_certifiably_nonprime(n):
            raise ValueError(f"No proof of compositeness for unlisted substring {n}")

    with TemporaryDirectory() as wd:
        wd = Path(wd)
        vcert = args.vcert.resolve(strict=True) if args.vcert else which("vcert")
        if vcert is None:
            parser.error("supply --vcert PATH or put the compiled checker on PATH")

        # Keep names short so the command also works with a modest ARG_MAX.
        for index, proof in enumerate(certs.values()):
            (wd / f"proof{index}").write_text(proof, encoding="ascii")
        for start in range(0, len(certs), 64):
            names = [f"proof{i}" for i in range(start, min(start + 64, len(certs)))]
            run([str(vcert), "-q", *names], cwd=wd, check=True)

    if len(digits) != 162 or len(certs) != 973 or len(certs) <= 6 * len(digits):
        raise ValueError("The exact census does not reproduce the stated counterexample")
    types = Counter(kind for proof in certs.values() for kind in re.findall(r"^Type (\w+)$", proof, re.M))
    print(f"{len(digits)} digits, {len(values)} distinct substring values, "
          f"exactly {len(certs)} primes > 6 × {len(digits)} = {6 * len(digits)}")
    print("Verified certificate steps:", ", ".join(f"{k}={types[k]}" for k in sorted(types)))


if __name__ == "__main__":
    main()
