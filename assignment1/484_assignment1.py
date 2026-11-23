# Investment Program in Python
# Calculates the growth of a $1000 investment at 7% annual return
# using the compound interest formula: A = P(1 + r)^n

# Input values
P = 1000     # P: original amount invested (the principal)
r = 0.07     # r: annual rate of return (7% written as a decimal)

# Print the table heading
print("Year    Amount")
print("-" * 18)

# Loop through each year from 1 to 30
# range(1, 31) stops before 31, so it includes year 30
for n in range(1, 31):
    # n: the number of years
    # A: the amount on deposit at the end of year n
    A = P * (1 + r) ** n

    # Display the year and amount (formatted as dollars with commas)
    print(f"{n:>4}    ${A:,.2f}")

# Print a blank line to separate the table from the summary
print()

# Display the amounts after 10, 20, and 30 years
for n in (10, 20, 30):
    A = P * (1 + r) ** n   # Apply the same formula for each milestone
    print(f"After {n} years: ${A:,.2f}")

    
