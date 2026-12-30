
import math

# no code needed, just multiply all the smallest primes while staying
# under the limit of 1_000_000 (1 million). That minimizes the amount
# of numbers that are relatively prime to the generated number, and maximizes
# the ratio of n / totient(n)

def main():
    N: int = 1_000_000 + 1

    best_ratio: float = 2.0 
    best_n: int = 2

    for n in range(2, N):
        num_relatively_prime: int = 0
        for i in range(1, n):
            if math.gcd(n, i) == 1:
                num_relatively_prime += 1
                if n / num_relatively_prime < best_ratio:
                    break

        num_relatively_prime = max(1, num_relatively_prime)
        ratio = n / num_relatively_prime
        if ratio > best_ratio:
            best_ratio = ratio
            best_n = n

    print(best_n)


if __name__ == "__main__":
    main()
