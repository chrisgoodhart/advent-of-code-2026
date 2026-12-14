def solve_input_p1(input_file):
    with open(input_file, 'r', encoding="utf-8") as file:
        content = file.readlines()
    ids = [int(x.rstrip()) for x in content]
    count_of_ids = {}
    for id in ids:
        if id in count_of_ids:
            count_of_ids[id] += 1
        else:
            count_of_ids[id] = 1
    sorted_count_of_ids = dict(sorted(count_of_ids.items(), key=lambda item: item[1], reverse=True))
    counts = list(sorted_count_of_ids.keys())
    return counts[0] * counts[1] * counts[2]

def solve_input_p2(input_file):
    with open(input_file, 'r', encoding="utf-8") as file:
        content = file.readlines()
    ids = [int(x.rstrip()) for x in content]
    count_of_ids = {}
    for id in ids:
        if id in count_of_ids:
            count_of_ids[id] += 1
        else:
            count_of_ids[id] = 1
    sorted_count_of_ids = dict(sorted(count_of_ids.items(), key=lambda item: item[1], reverse=False))
    counts = list(sorted_count_of_ids.keys())
    return counts[0] * counts[1] * counts[2]

def main():
    TEST_INPUT_FILE=r"C:\Users\christopher.goodhart\Documents\Git\advent-of-code-2026\inputs\day-1-test-input.txt"
    INPUT_FILE=r"C:\Users\christopher.goodhart\Documents\Git\advent-of-code-2026\inputs\day-1-real-input.txt"
    test_answer_p1 = solve_input_p1(TEST_INPUT_FILE)
    print("Test answer p1: ", test_answer_p1)
    real_answer_p1 = solve_input_p1(INPUT_FILE)
    print("Real answer p1: ", real_answer_p1)

    test_answer_p2 = solve_input_p2(TEST_INPUT_FILE)
    print("Test answer p1: ", test_answer_p2)
    real_answer_p2 = solve_input_p2(INPUT_FILE)
    print("Real answer p1: ", real_answer_p2)

if __name__ == "__main__":
    main()