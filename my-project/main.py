from dp import dynamic_programming
from bruteforce import brute_force
from greedy import greedy_algorithm
from compare import compare_results

cookies = []

print("===================================")
print("   COOKIE OPTIMIZATION SYSTEM")
print("===================================")

n = int(input("Enter number of cookies: "))

for i in range(n):
    print(f"\nCookie {i+1}")
    name = input("Name   : ")
    price = float(input("Price (RM): "))
    rating = int(input("Rating (1-10): "))

    cookies.append({
        "name": name,
        "price": price,
        "rating": rating
    })

budget = int(input("\nEnter Budget (RM): "))

dp_result = dynamic_programming(cookies, budget)
bf_result = brute_force(cookies, budget)
gr_result = greedy_algorithm(cookies, budget)

compare_results(dp_result, bf_result, gr_result)