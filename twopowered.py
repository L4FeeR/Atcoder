N, mod = map(int, input().split())

S = [[0] * (N + 1) for i in range(N + 1)]
binom = [[0] * (N + 1) for i in range(N + 1)]
for n in range(N + 1):
    S[n][n] = 1
    binom[n][0] = 1
    if n != 0:
        S[n][1] = 1
    for k in range(2, n):
        S[n][k] = (S[n - 1][k - 1] + k * S[n - 1][k]) % mod
    for k in range(1, n + 1):
        binom[n][k] = (binom[n - 1][k - 1] + binom[n - 1][k]) % mod

pow2 = [1] * (N + 1)
for i in range(1, N + 1):
    pow2[i] = pow2[i - 1] * 2 % mod


dp = [[0] * (N + 1) for _ in range(N + 1)]

for n in range(1, N + 1):
    dp[n][n] = sum(S[n][k] for k in range(1, n + 1)) % mod

ans = 1
for n in range(1, N + 1):
    coef = [0] * (N - n + 1)
    for pre in range(1, n + 1):
        rem = n - pre
        res2 = (pow2[pre] - 1) * pow2[rem] % mod

        p = 1
        for block in range(1, N - n + 1):
            p = p * res2 % mod
            coef[block] += dp[n][pre] * p
            coef[block] %= mod

    for add in range(1, N - n + 1):
        val = 0
        for block in range(1, add + 1):
            val += S[add][block] * coef[block]
            val %= mod

        dp[n + add][add] += val * binom[n + add][add]
        dp[n + add][add] %= mod

    ans += sum(dp[n]) * binom[N][n]
    ans %= mod

print(ans)
