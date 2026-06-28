import time

def greedy_algorithm(cookies, budget):
    start = time.perf_counter()

    # Kira ratio rating/price
    sorted_cookies = sorted(
        cookies,
        key=lambda x: x["rating"] / x["price"],
        reverse=True
    )

    selected = []
    total_price = 0
    total_rating = 0

    for cookie in sorted_cookies:
        if total_price + cookie["price"] <= budget:
            selected.append(cookie)
            total_price += cookie["price"]
            total_rating += cookie["rating"]

    end = time.perf_counter()

    return {
        "algorithm": "Greedy",
        "selected": selected,
        "total_price": total_price,
        "total_rating": total_rating,
        "time": end - start
    }
