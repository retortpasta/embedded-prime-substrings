"""Check the rational estimates in the billion-digit existence proof."""
from fractions import Fraction
from math import factorial

n = 10**9
first_length = 12

# exp(2.31) exceeds 10 already at this finite positive partial sum.
log10_upper = Fraction(231, 100)
exp_partial = sum(log10_upper**j / factorial(j) for j in range(11))
if exp_partial <= 10:
    raise ArithmeticError("upper bound on log(10)")

# For k >= 12, k/(k-1) <= 12/11. Rosser--Schoenfeld gives
# k p_k > (1 - 0.125506 k/(k-1))/log(10).
prime_density = Fraction(37, 100)
rs_factor = Fraction(125506, 1_000_000)
if (1 - rs_factor * Fraction(12, 11)) / log10_upper <= prime_density:
    raise ArithmeticError("prime probability bound")

# log(2) = 2 (1/3 + (1/3)^3/3 + ...), strictly larger than 2/3.
if n <= first_length * 2**26:
    raise ArithmeticError("logarithmic range")
harmonic_factor = 26 * Fraction(2, 3) - 1

# At length k, every unordered pair matches with probability 10^(-k).
collision_per_digit = n * Fraction(1, 2) * Fraction(1, 10**first_length) * Fraction(10, 9)
lower_per_digit = prime_density * harmonic_factor - collision_per_digit
if lower_per_digit != Fraction(10877, 1800) or lower_per_digit <= 6:
    raise ArithmeticError("final comparison")

print(f"n = {n:,}; expected distinct primes per digit > {lower_per_digit} > 6")
