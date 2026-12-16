def climb_stairs(n, memo=None):
    if memo is None:
        memo = {}

    if n == 1:
        return 1
    if n == 2:
        return 2

    if n in memo:
        return memo[n]

    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)

    return memo[n]


print(climb_stairs(2))
print(climb_stairs(3))
print(climb_stairs(5))