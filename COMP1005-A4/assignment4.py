PLAYER_COLOURS = ('red', 'blue', 'green', 'yellow', 'pink', 'orange', 'purple')

def load_map(filename: str) -> dict[str, list[str]]:
    
    loaded_map = {}

    file = open(filename, 'r')

    try:

        for line in file:

            line = line.strip()

            if not line: 
                continue

            if ":" in line:

                parts = line.split(':', 1)
                room = parts[0].strip().lower()
                connections = parts[1]

                connection_parts = connections.split(',')
                connections_list = []

                for connection in connection_parts:

                    clean_conn = connection.strip().lower()
                    
                    if clean_conn != "":
                        connections_list.append(clean_conn)
                
                loaded_map[room] = connections_list
            
            else:

                parts = line.split(',')
                cleaned_parts = []

                for part in parts:

                    clean_part = part.strip().lower()

                    if clean_part != "":

                        cleaned_parts.append(clean_part)
                
                if cleaned_parts:
                    room = cleaned_parts[0]
                    connections_list = cleaned_parts[1:]
                    loaded_map[room] = connections_list
    
    finally:

        file.close()       

    return loaded_map

def simplify_chat_line(line: str, rooms: dict[str, list[str]]) -> tuple[str, str]:

    if ":" not in line:

        return None
    
    # split the line in to 2 useful parts
    parts = line.split(':', 1)
    speaker_part = parts[0].strip().lower()
    message_part = parts[1].strip().lower()

    #colour in line (IL)
    colourIL = None

    # fine the colour mentioned in the line
    for colour in PLAYER_COLOURS:

        if colour in message_part and colour != speaker_part:
            colourIL = colour
            break
    
    # if no other colour is found assume the speaker is reffering to themselves
    if colourIL == None:

        colourIL = speaker_part
    
    # room in line

    roomIL = None

    # find a room mentioned in the message
    for room in rooms.keys():

        if room in message_part:

            roomIL = room
            break

    # if there is no room mentioned
    if roomIL == None:
        return None

    return (colourIL, roomIL)

def get_paths_from_file(filename: str, rooms: dict[str, list[str]]) -> dict[str, list[str]]:

    paths: dict[str, list[str]] = {}

    file = open(filename, 'r')
    try:
        for line in file:
            line = line.strip()
            if not line:
                continue
            
            result = simplify_chat_line(line, rooms)
            if result != None:
                colour, room = result
                # if we have not seen this colour before start a new list
                if colour not in paths:
                    paths[colour] = [room]
                else:
                    # avoid adding the same room twice in a row
                    if paths[colour][-1] != room:
                        paths[colour].append(room)
    finally:
        file.close()

    return paths

def is_valid_path(path: list[str], rooms: dict[str, list[str]]) -> bool:
    
    # no need to check if there is only 0 or 1 room in the path
    if len(path) < 2:

        return True

    for i in range(len(path) - 1):

        current_room = path[i]
        next_room = path[i + 1]

        if next_room not in rooms.get(current_room, []):

            return False
        
    return True

def get_lying_players(player_paths: dict[str, list[str]], rooms: dict[str, list[str]]) -> list[str]:

    lying_players = []

    for player, path in player_paths.items():

        # use the previously made is_valid_path function to test

        if is_valid_path(path, rooms) == False:

            lying_players.append(player)

    return lying_players


def print_connections(connections: dict[str, list[str]]):
   
   for key, values in connections.items():
        # convert the list of values to a string joined by "->"
        connections_str = "->".join(values)
        print(f"{key}: {connections_str}")
        
def run_tests():
    
    ''''
    print("\n= TESTING Loaded Map -------------------------------------------")
    game_map = load_map("D:\Code To Submit\Assignment 4\skeld.txt")
    print(game_map)
    print("END TESTING Loaded Map -------------------------------------------")

    print("\n= TESTING PRINT CONNECTIONS -------------------------------------------")
    print_connections(get_paths_from_file("D:\Code To Submit\Assignment 4\chatlog.txt", game_map))
    print("END PRINT CONNECTIONS -------------------------------------------")

    print("\n= TESTING PATHS -------------------------------------------")
    game_paths = get_paths_from_file("D:\Code To Submit\Assignment 4\chatlog.txt", game_map)
    print(game_paths)
    print("END TESTING PATHS -------------------------------------------")

    print("\n= TESTING VALID PATH -------------------------------------------")
    print("red", is_valid_path(game_paths["red"], game_map))
    print("blue", is_valid_path(game_paths["blue"], game_map))
    print("END TESTING VALID PATH -------------------------------------------")'
    '''


def main():
    """
    Main should not require any additional modifications.
    You can run additional tests in run_tests(), which is being called before main at the bottom of the file.
    """
    # Here's a sample so that you can get your print working before you begin.
    print("\n= Testing Print Connections")
    print_sample = {"From Here": ["To here", "And here", "Also here"], "Second Room": ["Connects here", "Also here", "And here as well!"]}
    print_connections(print_sample)
    
    print("\n= Loaded Map")
    game_map = load_map("skeld.txt")
    print_connections(game_map)
    
    print("\n= Player Paths")
    player_paths = get_paths_from_file("chatlog.txt", game_map)
    print_connections(player_paths)

    print("\n= Liars?")
    lying = get_lying_players(player_paths, game_map)
    for player in lying:
        print(f" - {player} is suspicious")

if __name__ == "__main__":
    main()