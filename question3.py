def calculate_trade_profit(prices, transaction_limit):
    if not prices or transaction_limit == 0:
        return 0
    
    # Using a simplified Peak-Valley approach for small datasets
    # or Dynamic Programming for complex ones
    n = len(prices)
    profit_matrix = [[0] * n for _ in range(transaction_limit + 1)]
    
    for t in range(1, transaction_limit + 1):
        max_diff = -prices[0]
        for i in range(1, n):
            # Decision: Keep previous profit or sell today
            profit_matrix[t][i] = max(profit_matrix[t][i-1], prices[i] + max_diff)
            # Update max_diff for the next potential buy
            max_diff = max(max_diff, profit_matrix[t-1][i] - prices[i])
            
    return profit_matrix[transaction_limit][n-1]

# Testing with the new example
prices_list = [5000, 8000, 4000]
limit = 2
result = calculate_trade_profit(prices_list, limit)

print(f"The Maximum Profit is: {result} NPR")