from itertools import permutations

def revenue_for(order):
    total = 0

    for month, r in enumerate(order):
        total += 100 * r ** (month + 1)

    return total


def find_best_order(rates):
    best_order = None
    best_revenue = -1

    for order in permutations(rates):
        revenue = revenue_for(order)

        if revenue > best_revenue:
            best_revenue = revenue
            best_order = order

    return best_revenue, best_order


rates = [0.01, 0.5, 0.75]

best_revenue, best_order = find_best_order(rates)

print("Максимальная выручка:", best_revenue)
print("Лучший порядок продажи:", best_order)

"""Вывод:
Максимальная выручка: 106.2501
Лучший порядок продажи: (0.5, 0.75, 0.01)
"""
