#!/usr/bin/python3
"""Prime Game"""


def isWinner(x, nums):
    """Determine the overall winner of x rounds of the Prime Game."""
    if not nums or x <= 0:
        return None

    rounds = min(x, len(nums))
    if rounds <= 0:
        return None

    max_n = max(nums[:rounds])
    if max_n < 1:
        return None

    # Sieve of Eratosthenes to find primes up to max_n
    is_prime = [True] * (max_n + 1)
    if max_n >= 0:
        is_prime[0] = False
    if max_n >= 1:
        is_prime[1] = False

    i = 2
    while i * i <= max_n:
        if is_prime[i]:
            multiple = i * i
            while multiple <= max_n:
                is_prime[multiple] = False
                multiple += i
        i += 1

    # Prefix count of primes <= index
    prime_counts = [0] * (max_n + 1)
    count = 0
    for num in range(1, max_n + 1):
        if is_prime[num]:
            count += 1
        prime_counts[num] = count

    maria_wins = 0
    ben_wins = 0

    for n in nums[:rounds]:
        if n < 2:
            ben_wins += 1
        elif prime_counts[n] % 2 == 1:
            maria_wins += 1
        else:
            ben_wins += 1

    if maria_wins > ben_wins:
        return "Maria"
    if ben_wins > maria_wins:
        return "Ben"
    return None