WAYPOINTS = "roygbv"
LONGEST_INSTRUCTIONS="rvbgyo"

def solve_input_p1(input_file):
    with open(input_file, 'r', encoding="utf-8") as file:
        lines = file.read().splitlines()
        
    answers = []
    for line in lines:
        answers.append(get_total_distance(line))
    
    return answers

def get_total_distance(instructions):
    total_distance = 0
    current_state = 'r'
    for instruction in instructions:
        distance, state = calculate_distance_from_instruction(instruction, current_state)
        total_distance += distance
        current_state = state
    return total_distance


def calculate_distance_from_instruction(instruction, current_state):
    state_int = convert_instruction_to_integer(current_state)
    instruction_int = convert_instruction_to_integer(instruction)
    if instruction_int <= state_int:
        instruction_int += 6
        
    distance = instruction_int - state_int
    next_state = get_next_state(distance, state_int)
    return distance, next_state

def get_next_state(distance, state_int):
    x = distance + state_int
    if x > 6:
        x -= 6
    return WAYPOINTS[x-1]

def convert_instruction_to_integer(instruction):
    return WAYPOINTS.find(instruction) + 1
    
def solve_input_p2(input_file):
    with open(input_file, 'r', encoding="utf-8") as file:
        lines = file.read().splitlines()

    

    answers = []
    for line in lines:
        counted_instructions = count_instructions(line)
        
        answers.append(get_max_distance(counted_instructions))
    
    return answers
        
def count_instructions(instructions):
    counts = {instruction: instructions.count(instruction) for instruction in LONGEST_INSTRUCTIONS}
    return counts


def get_next_farthest_state(state, instruction, count):
    if count == 0:
        return 0, state
    
    initial_distance, next_state = calculate_distance_from_instruction(instruction, state)
    distance = initial_distance + (count - 1) * 6
    
    return distance, next_state

def get_max_distance(counted_instructions):
    current_state = 'r'
    total_distance = 0
    for instruction in counted_instructions:
        distance, state = get_next_farthest_state(current_state, instruction, counted_instructions[instruction])
        total_distance += distance
        current_state = state
    
    return total_distance

def main():
    TEST_INPUT_FILE=r"..\inputs\day-2-test-input.txt"
    INPUT_FILE=r"..\inputs\day-2-real-input.txt"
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