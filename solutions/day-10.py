def solve_input_p1(input_file):
    with open(input_file, 'r') as f:
        lines = f.read().splitlines()

    breaks = [-1]
    for i in range(len(lines)):
        line = lines[i]
        if len(line) == 0:
            breaks.append(i)
    breaks.append(len(lines))

    regions = []
    for i in range(len(breaks)-1):
        start = breaks[i]+1
        end = breaks[i+1]
        #print(start, end)
        regions.append(lines[start:end])

    print(regions)

    return 0

def main():
    TEST_INPUT_FILE=r"C:\Users\christopher.goodhart\Documents\Git\advent-of-code-2026\inputs\day-10-test-input.txt"
    INPUT_FILE=r"C:\Users\christopher.goodhart\Documents\Git\advent-of-code-2026\inputs\day-10-real-input.txt"
    test_answer_p1 = solve_input_p1(TEST_INPUT_FILE)
    print("Test answer p1: ", test_answer_p1)
    #real_answer_p1 = solve_input_p1(INPUT_FILE)
    #print("Real answer p1: ", real_answer_p1)

    #test_answer_p2 = solve_input_p2(TEST_INPUT_FILE)
    #print("Test answer p1: ", test_answer_p2)
    #real_answer_p2 = solve_input_p2(INPUT_FILE)
    #print("Real answer p1: ", real_answer_p2)

if __name__ == "__main__":
    main()