print("Hello! Welcome to the Raven Runner Loot Box Purchasing System.")
name = input("First, what's your name? Enter it here: ")

b = ["The GeeGee", "The Raven", "The Three-Eyed Raven"] #boxes
p = [1.50, 3.00, 7.99] #prices
s = -1 #selection
n = 0 #number of boxes

while s not in [1, 2, 3]:

    s = int(input(f"""Please select a loot box from the menu below:
       1. [Common]    {b[0]} ({p[0]:.2f})
       2. [Rare]      {b[1]} ({p[1]:.2f})
       3. [Epic]      {b[2]} ({p[2]:.2f})
    Selection: """))

    if s not in [1, 2, 3]:

        print("Error: That was not a valid selection. Please enter a number between 1-3")

n = int(input(f"""How many {b[s-1]} ({p[s-1]:.2f}) would you like to purchase?
    Enter here: """))

print(f"""Thanks, {name}! Here is your receipt: 
---------------------------------
{n}x    {b[s-1]} ({p[s-1]:.2f})
---------------------------------
Total Cost: ${(p[s-1] * n):.2f}
Thank you, and may the odds be never in your favour!""")