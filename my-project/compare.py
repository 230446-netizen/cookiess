def display_result(result):
    print("\n========================================")
    print(f"Algorithm : {result['algorithm']}")
    print("========================================")

    print("Selected Cookies:")

    if len(result["selected"]) == 0:
        print("No cookies selected.")
    else:
        for cookie in result["selected"]:
            print(f"- {cookie['name']} (RM{cookie['price']}, Rating {cookie['rating']})")

    print(f"\nTotal Price  : RM{result['total_price']}")
    print(f"Total Rating : {result['total_rating']}")
    print(f"Execution Time : {result['time']:.8f} seconds")


def compare_results(dp, brute, greedy):
    print("\n\n========== FINAL RESULTS ==========")

    display_result(dp)
    display_result(brute)
    display_result(greedy)

    print("\n========== COMPARISON ==========")

    print(f"{'Algorithm':20}{'Rating':10}{'Price':10}{'Time(s)'}")
    print("-" * 55)

    for result in [dp, brute, greedy]:
        print(
            f"{result['algorithm']:20}"
            f"{result['total_rating']:<10}"
            f"{result['total_price']:<10}"
            f"{result['time']:.8f}"
        )

    print("\nConclusion:")
    print("- Dynamic Programming gives the optimal solution.")
    print("- Brute Force also gives the optimal solution but is slower.")
    print("- Greedy is faster but may not always produce the optimal solution.")