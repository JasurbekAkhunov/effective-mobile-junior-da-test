from __future__ import annotations


def is_isomorphic(s: str, t: str) -> bool:
    """Check whether two strings are isomorphic.

    Two strings are isomorphic if each character from s can be mapped
    to one unique character from t while preserving order.
    """
    if len(s) != len(t):
        return False

    mapping_s_to_t: dict[str, str] = {}
    used_t_chars: set[str] = set()

    for ch_s, ch_t in zip(s, t):
        if ch_s in mapping_s_to_t:
            if mapping_s_to_t[ch_s] != ch_t:
                return False
        else:
            if ch_t in used_t_chars:
                return False

            mapping_s_to_t[ch_s] = ch_t
            used_t_chars.add(ch_t)

    return True


def missing_number(nums: list[int]) -> int:
    """Return the only missing number from the sequence 1, 2, ..., n.

    The input list contains n - 1 numbers.
    """
    n = len(nums) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


def prime_factors(n: int) -> list[int]:
    """Return prime factorization of a natural number n."""
    if n < 1:
        raise ValueError("n must be a natural number")

    factors: list[int] = []
    divisor = 2

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor

        # After checking 2, it is enough to check only odd divisors.
        divisor += 1 if divisor == 2 else 2

    if n > 1:
        factors.append(n)

    return factors


if __name__ == "__main__":
    print("is_isomorphic('paper', 'title') =", is_isomorphic("paper", "title"))
    print("missing_number([1, 2, 3, 4, 5, 6, 8, 9, 10, 11]) =",
          missing_number([1, 2, 3, 4, 5, 6, 8, 9, 10, 11]))
    print("prime_factors(56) =", prime_factors(56))
