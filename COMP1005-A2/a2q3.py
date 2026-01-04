import random

random.seed()

print("Hello! Welcome to the Raven Runner Loot Box Purchasing System.")
name = input("First, what's your name? Enter it here: ")

b = ["The GeeGee", "The Raven", "The Three-Eyed Raven"] #boxes
p = [1.50, 3.00, 7.99] #prices
s = -1 #selection
n = 0 #number of boxes
q = [0, 0, 0] #quantity

#opening of boxes function
def open_box(amount: int, box_type: str):

    n = 0

    if box_type == "The GeeGee":

        for i in range(amount):

            print(f"Opening common box {i + 1}")

            for j in range(random.randint(3, 5)):

                n = random.random()

                if (n <= 0.8):
                    print("    It's a common item!")
                
                elif (0.8 < n <= 0.95):
                    print("    It's a rare item!")
                
                else:
                    print("    It's an epic item!")
    
    elif box_type == "The Raven":

        for i in range(amount):

            print(f"Opening rare box {i + 1}")

            for j in range(random.randint(3, 5)):

                n = random.random()

                if (n <= 0.5):
                    print("    It's a common item!")
                
                elif (0.5 < n <= 0.9):
                    print("    It's a rare item!")
                
                else:
                    print("    It's an epic item!")
    
    else:

        for i in range(amount):

            print(f"Opening epic box {i + 1}")

            for j in range(random.randint(3, 5)):

                n = random.random()

                if (n <= 0.30):
                    print("    It's a common item!")
                
                elif (0.30 < n <= 0.80):
                    print("    It's a rare item!")
                
                else:
                    print("    It's an epic item!")

while True:

    s = int(input(f"""Please select a loot box from the menu below:
       1. [Common]    {b[0]} ({p[0]:.2f})
       2. [Rare]      {b[1]} ({p[1]:.2f})
       3. [Epic]      {b[2]} ({p[2]:.2f})
       4. Complete Purchase
    Selection: """))
    
    if s in [1, 2, 3]:

        n = int(input(f"""How many {b[s-1]} ({p[s-1]:.2f}) would you like to purchase?
    Enter here: """))
        
        q[s-1] += n

    elif s not in [1, 2, 3, 4]:

        print("Error: That was not a valid selection. Please enter a number between 1-4")
    
    else:

        break

print(f"""Thanks, {name}! Here is your receipt: 
---------------------------------
{q[0]}x    {b[0]} ({p[0]:.2f})
{q[1]}x    {b[1]} ({p[1]:.2f})
{q[2]}x    {b[2]} ({p[2]:.2f})
---------------------------------
Total Cost: ${(p[0] * q[0]) + (p[1] * q[1]) + (p[2] * q[2]):.2f}
Good Luck!
""")

print("""Time to open boxes!
---------------------------------""")

open_box(q[0], b[0])
open_box(q[1], b[1])
open_box(q[2], b[2])