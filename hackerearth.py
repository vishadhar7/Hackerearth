# %%
def is_palindrome(s):
    if s == s[::-1]:
        return "YES"
    else:
        return "NO"

# %%
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
print(fib(10))

# %%
def countSwaps(a):
    n = len(a)
    num_swaps = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                num_swaps += 1
    print(f"Array is sorted in {num_swaps} swaps.")
    print(f"First Element: {a[0]}")
    print(f"Last Element: {a[n - 1]}")


