def solve_input_p1(input_file):
    regions = parse_regions_from_file(input_file)

    answer = 1
    for region in regions:
        answer *= solve_region(region)

    return answer

def solve_region(region):
    region_x = len(region[0])
    region_y = len(region)
    
    distances = [[-1 for j in range(region_x)] for i in range(region_y)]            
    shelters = []
    robots = []
    for i in range(region_y):
        for j in range(region_x):
            if region[i][j] == 'S':
                shelters.append((i, j))
                distances[i][j] = 0
            elif region[i][j] == '@':
                robots.append((i, j))
    
    for shelter in shelters:
        visited = [[False for j in range(region_x)] for i in range(region_y)]
        visited[shelter[0]][shelter[1]] = True
        valid_initial_neighbors = get_valid_neighbors(region, (shelter[0], shelter[1]), visited)
        for neighbor in valid_initial_neighbors:
            distances[neighbor[0]][neighbor[1]] = 1
        need_to_visit = valid_initial_neighbors.copy()
        
        while len(need_to_visit):
            next_point = need_to_visit.pop()
            y = next_point[0]
            x = next_point[1]
            current_distance = distances[y][x]
            visited[y][x] = True
            
            valid_neighbors = get_valid_neighbors(region, next_point, visited)
            for neighbor in valid_neighbors:
                distances[neighbor[0]][neighbor[1]] = current_distance + 1
                need_to_visit.append(neighbor)
                
            
    robot_distances = [distances[robot[0]][robot[1]] for robot in robots]

    return sum(robot_distances)

def solve_input_p2(input_file):
    regions = parse_regions_from_file(input_file)

    answer = 1
    for region in regions:
        answer *= solve_region_broadcast(region)

    return answer

def solve_region_broadcast(region):
    region_x = len(region[0])
    region_y = len(region)

    distances = [[-1 for j in range(region_x)] for i in range(region_y)]
    shelters = []
    robots = []
    for i in range(region_y):
        for j in range(region_x):
            if region[i][j] == 'S':
                shelters.append((i, j))
                distances[i][j] = 0
            elif region[i][j] == '@':
                robots.append((i, j))

    for shelter in shelters:
        visited = [[False for j in range(region_x)] for i in range(region_y)]
        visited[shelter[0]][shelter[1]] = True
        valid_initial_neighbors = get_valid_neighbors(region, (shelter[0], shelter[1]), visited)
        for neighbor in valid_initial_neighbors:
            distances[neighbor[0]][neighbor[1]] = 1
        need_to_visit = valid_initial_neighbors.copy()

        while len(need_to_visit):
            next_point = need_to_visit.pop()
            y = next_point[0]
            x = next_point[1]
            current_distance = distances[y][x]
            visited[y][x] = True

            valid_neighbors = get_valid_neighbors(region, next_point, visited)
            for neighbor in valid_neighbors:
                distances[neighbor[0]][neighbor[1]] = current_distance + 1
                need_to_visit.append(neighbor)

    robot_distances = [distances[robot[0]][robot[1]] for robot in robots]
    instructions = []
    print()
    print(robots)
    while any(robot_distances):
        moves = evaluate_moves(robots, distances)
        best_move = min(moves.items(), key=lambda item: item[1])
        instruction = best_move[0]
        robots = move_robots(region, robots, instruction)
        print(robots)
        robot_distances = [distances[robot[0]][robot[1]] for robot in robots]
    #print(evaluate_moves(robots, distances))
    

    return sum(robot_distances)

def move_robots(region, robots, instruction):
    new_robots = []
    for robot in robots:
        if instruction == 'R':
            next_y = robot[0]
            next_x = robot[1] + 1
        elif instruction == 'L':
            next_y = robot[0]
            next_x = robot[1] - 1
        elif instruction == 'U':
            next_y = robot[0] - 1
            next_x = robot[1]
        else:
            next_y = robot[0] + 1
            next_x = robot[1]
        next_point = (next_y, next_x)
        if is_valid_point(region, next_point):
            new_robots.append(next_point)
        else:
            new_robots.append(robot)
    
    return new_robots

def evaluate_moves(robots, distances):
    moves = ['R', 'L', 'U', 'D']
    evaluations = {}
    for move in moves:
        evaluation = 0
        for robot in robots:
            current_distance = distances[robot[0]][robot[1]]
            if move == 'R':
                next_y = robot[0]
                next_x = robot[1] + 1
            elif move == 'L':
                next_y = robot[0]
                next_x = robot[1] - 1
            elif move == 'U':
                next_y = robot[0] - 1
                next_x = robot[1] 
            else:
                next_y = robot[0] + 1
                next_x = robot[1]
            next_distance = distances[next_y][next_x]
            if next_distance == -1:
                evaluation += 0
            else:
                evaluation += next_distance - current_distance
        evaluations[move] = evaluation
    return evaluations
            
                

def get_valid_neighbors(region, point, visited):
    y = point[0]
    x = point[1]    
    valid_neighbors = []
    
    possible_neighbors = [(y, x + 1), (y, x - 1), (y + 1, x), (y - 1, x)]
    for neighbor in possible_neighbors:
        if is_valid_point(region, neighbor):
            if not(visited[neighbor[0]][neighbor[1]]):
                valid_neighbors.append(neighbor)
        
    return valid_neighbors

def is_valid_point(region, point):
    region_y = len(region)
    region_x = len(region[0])
    y = point[0]
    x = point[1]
    valid_paths = ['@', '.']
    
    if 0 <= x < region_x and 0 <= y < region_y:
        if region[y][x] in valid_paths:
            return True
    return False
        
def parse_regions_from_file(input_file):
    with open(input_file, 'r') as f:
        lines = f.read().splitlines()

    breaks = [-1]
    for i in range(len(lines)):
        line = lines[i]
        if len(line) == 0:
            breaks.append(i)
    breaks.append(len(lines))

    regions = []
    for i in range(len(breaks) - 1):
        start = breaks[i] + 1
        end = breaks[i + 1]
        regions.append(lines[start:end])
        
    return regions

def main():
    TEST_INPUT_FILE=r"..\inputs\day-10-test-input.txt"
    INPUT_FILE=r"..\inputs\day-10-real-input.txt"
    test_answer_p1 = solve_input_p1(TEST_INPUT_FILE)
    print("Test answer p1: ", test_answer_p1)
    real_answer_p1 = solve_input_p1(INPUT_FILE)
    print("Real answer p1: ", real_answer_p1)

    test_answer_p2 = solve_input_p2(TEST_INPUT_FILE)
    print("Test answer p2: ", test_answer_p2)
    real_answer_p2 = solve_input_p2(INPUT_FILE)
    print("Real answer p2: ", real_answer_p2)

if __name__ == "__main__":
    main()