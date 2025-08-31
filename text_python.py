
x = 20
y = 30
z = 10
total_budget = 300
total_cost = x + y + z
print(f"total budget = {total_budget}")
print(f"total cost = {total_cost}")

if total_cost <= total_budget:
    print("money is left")
    w = total_budget - total_cost
    print(f"left {w}")
else:
    print("you need more")
    n = total_cost - total_budget
    print(f"you need {n}")

