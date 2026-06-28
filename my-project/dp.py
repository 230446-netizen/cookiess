import time


def dynamic_programming(cookies, budget):

    start = time.perf_counter()

    n = len(cookies)

    # Convert budget kepada integer untuk DP table
    budget_int = int(budget)

    # DP Table
    dp = [[0 for _ in range(budget_int + 1)] for _ in range(n + 1)]


    # Build DP Table
    for i in range(1, n + 1):

        price = int(cookies[i - 1]["price"])
        rating = cookies[i - 1]["rating"]

        for w in range(budget_int + 1):

            if price <= w:

                dp[i][w] = max(
                    rating + dp[i-1][w-price],
                    dp[i-1][w]
                )

            else:

                dp[i][w] = dp[i-1][w]


    # Trace back selected cookies
    selected = []

    total_price = 0

    w = budget_int


    for i in range(n,0,-1):

        if dp[i][w] != dp[i-1][w]:

            selected.append(cookies[i-1])

            total_price += cookies[i-1]["price"]

            w -= int(cookies[i-1]["price"])


    selected.reverse()


    end = time.perf_counter()


    return {

        "algorithm": "Dynamic Programming",

        "selected": selected,

        "total_price": round(total_price,2),

        "total_rating": dp[n][budget_int],

        "time": end-start,

        "dp_table": dp

    }