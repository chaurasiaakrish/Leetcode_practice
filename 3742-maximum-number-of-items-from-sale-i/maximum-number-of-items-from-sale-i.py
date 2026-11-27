from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    n = len(items)

    # 1. Calculate the total items gained from the FIRST purchase of item i:
    #    1 (the item itself) + 1 for every other item j whose factor is divisible by items[i][0]
    first_purchase_gain = [1] * n
    for i in range(n):
      fac_i = items[i][0]
      for j in range(n):
        if i != j and items[j][0] % fac_i == 0:
          first_purchase_gain[i] += 1

    # dp[b] = maximum items obtainable with budget b
    dp = [0] * (budget + 1)

    for i in range(n):
      cost = items[i][1]
      gain = first_purchase_gain[i]

      # 2. 0/1 Knapsack step (iterate backwards):
      #    Buy the FIRST copy of item i to get `gain` items
      for b in range(budget, cost - 1, -1):
        dp[b] = max(dp[b], dp[b - cost] + gain)

      # 3. Unbounded Knapsack step (iterate forwards):
      #    Buy ADDITIONAL copies of item i (each extra copy only gives +1 item)
      for b in range(cost, budget + 1):
        dp[b] = max(dp[b], dp[b - cost] + 1)

    return dp[budget]