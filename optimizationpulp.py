# Task-4: Optimization Model using Linear Programming
# Author: Priya
# Description: Profit maximization using PuLP
print("Program started")
import pulp

# Create optimization problem
model = pulp.LpProblem("Profit_Maximization", pulp.LpMaximize)

# Decision variables
# x -> Product A
# y -> Product B
x = pulp.LpVariable('Product_A', lowBound=0)
y = pulp.LpVariable('Product_B', lowBound=0)

# Objective function
model += 40 * x + 30 * y

# Constraints
model += 2 * x + y <= 120   # Labor constraint
model += x + y <= 100       # Raw material constraint

# Solve the problem
model.solve()

# Output results
print("Status:", pulp.LpStatus[model.status])
print("Optimal units of Product A:", x.value())
print("Optimal units of Product B:", y.value())
print("Maximum Profit:", pulp.value(model.objective))
