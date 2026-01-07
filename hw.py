class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight

def knapsack_01(W, arr):
    n = len(arr)

    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            if arr[i-1].weight <= w:
                dp[i][w] = max(
                    arr[i-1].profit + dp[i-1][w - arr[i-1].weight],
                    dp[i-1][w]
                )
            else:
                dp[i][w] = dp[i-1][w]

    return dp[n][W]

if __name__ == "__main__":
    W = 50
    arr = [Item(80, 30), Item(60, 10), Item(40, 20)]

    max_val = knapsack_01(W, arr)
    print(max_val)
