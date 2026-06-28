import time

def brute_force(cookies, budget):
    start = time.perf_counter()

    n = len(cookies)

    best_rating = 0
    best_price = 0
    best_selection = []

    # Cuba semua kombinasi (2^n)
    for mask in range(1 << n):
        current_price = 0
        current_rating = 0
        current_selection = []

        for i in range(n):
            if mask & (1 << i):
                current_price += cookies[i]["price"]
                current_rating += cookies[i]["rating"]
                current_selection.append(cookies[i])

        if current_price <= budget and current_rating > best_rating:
            best_rating = current_rating
            best_price = current_price
            best_selection = current_selection

    end = time.perf_counter()

    return {
        "algorithm": "Brute Force",
        "selected": best_selection,
        "total_price": best_price,
        "total_rating": best_rating,
        "time": end - start
    }
