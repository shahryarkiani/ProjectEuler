def main():
    best_num_solutions: int = 0
    best_p: int = 0

    for p in range(12, 1001):

        num_solutions: int = 0

        # c > b > a
        # once a == p/3, we're going to exceed the perimiter
        for a in range (1, p // 3 + 1):
            # once b = p - a, there's nothing left over for C
            for b in range((p - 2 * a) // 2, p - a):
                c = p - b - a
                if a > c: # the hypotenuse can't be the hypotenuse anymore
                    break
                if a + b > c and is_right_triangle(a, b, c): 
                    num_solutions += 1

        if num_solutions > best_num_solutions:
            best_p = p
            best_num_solutions = num_solutions

    print(best_p)


# isoceles right triangles can't have an integer hypotenuse (if the sides are integer length)
# 

# generate A and B values, then see if C is an integer?
# then see if A + B + C == P 
# is it a triangle? a + b > c
# a^2 + b^2 == c^2
def is_right_triangle(a: int, b: int, c: int) -> bool:
    return a * a + b * b == c * c

if __name__ == "__main__":
    main()
