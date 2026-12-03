# Format program instructions as list of steps
steps = []
with open("inputs/day_2_input.txt", "r", encoding="utf-8") as file:
    file = file.read().strip()
    for i in file:
        steps.append(i)

# Part 1: Calculate total movement distance for the instructions

def get_distance(instructions):

    total_distance = 0

    # Distance between waypoints based on 'r'
    next_position = {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    # Adjustment for distance calculation based on each current position
    change = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    # distance = next_position - change
    # if distance < 1:
        # distance += 6
    # e.g. gr -> 6 - 3 = 3; yo -> 1 - 2 + 6 = 5

    # Calculate distance travelled for each step
    for c, i in enumerate(instructions):
        next_waypoint = instructions[c]
        if c == 0:
            current_waypoint = 'r'
        else:
            current_waypoint = instructions[c-1]
        
        distance = next_position[next_waypoint] - change[current_waypoint]
        if distance < 1:
            distance += 6

        # Make sure no individual step has a distance > 6
        # if distance > 6:
            # print(distance)
        total_distance += distance

    return total_distance

print(get_distance(steps))

# Part 2: Rearrange programme to maximise distance travelled each step, and calculate new total distance

def get_maximised_distance(instructions):
    maximised_distance = 0

    order = ['r', 'v', 'b', 'g', 'y', 'o']

    for c, i in enumerate(order):
        # Only proceed if the waypoint exists in the list of steps.
        if instructions.count(i) > 0:
            # 'r' is the first step, so will always have a distance of 6.
            if i == 'r':
                maximised_distance += (instructions.count(i) * 6)
            # First instance of each waypoint will be less than 6
            else:
                maximised_distance += ((instructions.count(i) - 1) * 6)
            # Calculate distance travelled between waypoints with different letters
            next_waypoint_distance = 5
            next_waypoint = c+1
            while next_waypoint_distance > 0 and next_waypoint < len(order):
                if order[next_waypoint] in instructions:
                    print("The next letter after " + order[c] + " is " + order[next_waypoint] + "! Adding " + str(next_waypoint_distance) + " to the total distance.")
                    maximised_distance += next_waypoint_distance
                    break
                else:
                    next_waypoint_distance -=1
                    next_waypoint += 1

    return maximised_distance

print(get_maximised_distance(steps))