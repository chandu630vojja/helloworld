def parse_input():
    """Read and parse input data."""
    try:
        count = int(input().strip())
        input().strip()  # Skip blank line
        shuffled_list = []
        for _ in range(count):
            shuffled_list.append(input().strip())
        input().strip()  # Skip blank line
        original_list = []
        for _ in range(count):
            original_list.append(input().strip())
        return shuffled_list, original_list
    except (ValueError, EOFError) as e:
        print(f"Error reading input: {e}")
        return [], []

def calculate_minimum_moves(shuffled_list, original_list):
    """
    Calculate minimum operations needed to transform shuffled to original order.
    
    Strategy: Find the longest subsequence that's already in correct relative order.
    The remaining elements need to be moved.
    """
    if not shuffled_list or not original_list:
        return 0
    
    if len(shuffled_list) != len(original_list):
        return -1
    
    list_size = len(shuffled_list)
    
    # Map each element to its position in shuffled list
    position_map = {}
    for index, value in enumerate(shuffled_list):
        position_map[value] = index
    
    # Create sequence of positions based on original order
    position_sequence = []
    for element in original_list:
        if element not in position_map:
            return -1
        position_sequence.append(position_map[element])
    
    # Find longest increasing subsequence length
    max_increasing_length = 1
    current_length = 1
    
    for idx in range(1, list_size):
        if position_sequence[idx] > position_sequence[idx - 1]:
            current_length += 1
            max_increasing_length = max(max_increasing_length, current_length)
        else:
            current_length = 1
    
    # Minimum moves = total elements - longest already ordered subsequence
    return list_size - max_increasing_length

def execute():
    """Main execution function."""
    shuffled_data, original_data = parse_input()
    
    if not shuffled_data or not original_data:
        print(0)
        return
    
    result = calculate_minimum_moves(shuffled_data, original_data)
    print(result)

if __name__ == "__main__":
    execute()
