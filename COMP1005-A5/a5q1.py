"""
    These variables should not remain global!
    Example inputs and outputs:

    sort_enemies( player_pos, enemy_positions)

    Output:
    [(11, 10), (11, 11), (12, 10), (13, 10), (13, 13), (15, 10), (15, 15), (20, 10)]
"""

import math

def sort_enemies(pPos: tuple[int, int], ePos: list[tuple[int, int]]):

    n = len(ePos)

    swapped = True

    # perform cocktail shaker sort
    while swapped:

        swapped = False

        # forward pass
        for i in range(n - 1):

            # find if the distance between the enemy at position i and the player position is greater than the
            # distance between the next enemy and the player same player position
            if eDistance(pPos, ePos[i]) > eDistance(pPos, ePos[i + 1]):

                # if the above condition is true, swap the elements
                ePos[i], ePos[i + 1] = ePos[i + 1], ePos[i]
                print(f"Swapping {ePos[i]} with {ePos[i + 1]} in forward pass")
                swapped = True
        
        # if no elements were swapped, we already have an ordered list
        if not swapped:

            break

        # set swapped variable back to False to continue sort
        swapped = False
        
        # backward pass
        # start at n - 2 to avoid not being able to compare element in front of element i
        # (it would be impossible if we started at n - 1 since that would be the LAST element in the list)
        for i in range(n - 2, -1, -1):

            # find if the distance between the enemy at position i and the player position is greater than the
            # distance between the next enemy and the same player position
            if eDistance(pPos, ePos[i]) > eDistance(pPos, ePos[i + 1]):

                # if the above condition is true, swap the elements
                ePos[i], ePos[i + 1] = ePos[i + 1], ePos[i]
                print(f"Swapping {ePos[i]} with {ePos[i + 1]} in backward pass")
                swapped = True

def eDistance(pPos: tuple[int, int], ePos: tuple[int, int]):

    # assign player and enemy X and Y positions to their respective variables
    # "a" is player and "b" is enemy
    aX = pPos[0]
    aY = pPos[1]
    bX = ePos[0]
    bY = ePos[1]

    # use Euclidean distance calculation
    d = math.sqrt(((bX - aX)**2) + ((bY - aY)**2))

    # return the found distance
    return d

def main():

    player_pos = (10, 10)
    enemy_positions = [(20, 10), (13, 13), (11, 10), (15, 15), (12, 10), (13, 10), (15, 10), (11, 11)]

    # run sorting algorithm
    sort_enemies(player_pos, enemy_positions)
    #print output
    print("Sorted list:", enemy_positions)

if __name__ == "__main__":
    main()