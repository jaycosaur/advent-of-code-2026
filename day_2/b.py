starter_robot_program = ""
waypoints = "roygbv"


def rearrange_program(program):
    entries = []
    for a in "rvbgyo":
        count = program.count(a)
        for b in range(0, count):
            entries.append(a)

    return entries


starting_point = 0
total_distance = 0
last_letter = waypoints[starting_point]


for instruction in rearrange_program(starter_robot_program):
    next_position = waypoints.find(instruction)
    current_position = waypoints.find(last_letter)
    if next_position > current_position:
        increment = next_position - current_position
    else:
        increment = next_position + (len(waypoints) - current_position)

    total_distance += increment
    last_letter = instruction

print(total_distance)
