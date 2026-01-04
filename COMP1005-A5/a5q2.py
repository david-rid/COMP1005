"""
    These variables should not remain global!
    Example inputs and outputs:

    search(4, 3,  skeld_map, [])) [4, 0, 1, 2, 3]
    search(11, 3, skeld_map, [])) []
    search(3, 11, skeld_map, [])) [3, 1, 0, 4, 5, 12, 9, 10, 11]
    search(1, 8,  skeld_map, [])) [1, 0, 8]
"""

def search(vertex: int, goal: int, graph: list[list[int]], explored: list):

    # the current vertex is now "explored"
    explored.append(vertex)

    # base case, the current vertex is the goal
    if vertex == goal:

        return [vertex]
    
    # recursively explore each adjacent vertex
    # v simpily stands for vertex
    for v in graph[vertex]:

        # if the vertex has not been explored
        if v not in explored:

            # search for the path between the vertex and the goal
            path = search(v, goal, graph, explored)
        
            # if path is not empty / there is a path that has been found
            if path:

                # return the start (vertex) plus the list "path"
                return [vertex] + path
    
    # if no path was found between any neighbor return an empty list
    return []

def main():

    skeld_map = [   [1, 4, 5, 6, 8, 9],
                [0, 2, 3, 7],
                [1, 3, 7],
                [1, 2, 7],
                [0, 5],
                [0, 4, 6, 7, 12, 13],
                [5, 7],
                [1, 2, 3, 5, 6],
                [9],
                [10, 11, 12],
                [9, 11, 12],
                [9, 10, 12],
                [9, 10, 11],
                [12]
            ]

    vertex_names = [
        "Cafeteria",
        "Weapons",
        "O2",
        "Navigation",
        "Admin",
        "Storage",
        "Communications",
        "Shields",
        "Medbay",
        "Upper Engine",
        "Reactor",
        "Security",
        "Lower Engine",
        "Electrical"
    ]

    # test code as according to provided example inputs / outputs
    print(search(4, 3,  skeld_map, []))
    print(search(11, 3, skeld_map, []))
    print(search(3, 11, skeld_map, []))
    print(search(1, 8,  skeld_map, []))


if __name__ == "__main__":

    main()
