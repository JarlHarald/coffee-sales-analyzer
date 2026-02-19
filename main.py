"""
Coffee Sales Analyzer
Author: Thorbjorn Yttergard
Date: 19 February 2026
Description:
This script calculates total revenue from coffee sales
using Python dictionaries and functions.
"""

sales = {"Latte": 12, "Flat White": 9, "Espresso": 6, "Filter": 4}
prices = {"Latte": 3.5, "Flat White": 3.2, "Espresso": 2.5, "Filter": 2.8}

def calculate_total_revenue(sales, prices):
    total_revenue = 0
    for item in sales:
        total_revenue += sales[item] * prices[item]
    return total_revenue

result = calculate_total_revenue(sales, prices)
print(f"Revenue: £{result:.2f}")