def read_input():
    """
    Reads input data for shuffled and original sequences.
    Returns two lists of strings.
    """
    try:
        n = int(input().strip())
        if n <= 0:
            raise ValueError("Number of elements must be positive")
        
        # Skip empty line
        input().strip()
        
        shuffled = []
        for _ in range(n):
            line = input().strip()
            if not line:
                raise ValueError("Empty element found in shuffled sequence")
            shuffled.append(line)
        
        # Skip empty line
        input().strip()
        
        original = []
        for _ in range(n):
            line = input().strip()
            if not line:
                raise ValueError("Empty element found in original sequence")
            original.append(line)
        
        return shuffled, original
    
    except ValueError as e:
        print(f"Input error: {e}")
        raise
    except EOFError:
        print("Error: Unexpected end of input")
        raise


def calculate_minimum_moves(shuffled_list, target_list):
    """
    Calculates the minimum number of move operations needed to transform
    the shuffled list into the target list order.
    
    Strategy: Find the longest subsequence that is already in correct relative order.
    The remaining elements need to be moved.
    
    Args:
        shuffled_list: Current order of elements
        target_list: Desired order of elements
    
    Returns:
        Minimum number of move operations required
    """
    if not shuffled_list or not target_list:
        return 0
    
    n = len(shuffled_list)
    
    # Validate that both lists have same elements
    if set(shuffled_list) != set(target_list):
        raise ValueError("Shuffled and target lists must contain the same elements")
    
    if len(shuffled_list) != len(target_list):
        raise ValueError("Lists must have the same length")
    
    # Create mapping: element -> its position in shuffled list
    element_positions = {}
    for index, element in enumerate(shuffled_list):
        if element in element_positions:
            raise ValueError(f"Duplicate element found: {element}")
        element_positions[element] = index
    
    # Build position sequence based on target order
    position_sequence = []
    for element in target_list:
        if element not in element_positions:
            raise ValueError(f"Element {element} in target not found in shuffled list")
        position_sequence.append(element_positions[element])
    
    # Find longest increasing subsequence length
    max_increasing_length = 1
    current_length = 1
    
    for i in range(1, n):
        if position_sequence[i] > position_sequence[i - 1]:
            current_length += 1
            max_increasing_length = max(max_increasing_length, current_length)
        else:
            current_length = 1
    
    # Elements not in longest increasing subsequence need to be moved
    return n - max_increasing_length


def main():
    """
    Main function to orchestrate input reading and calculation.
    """
    try:
        shuffled, original = read_input()
        result = calculate_minimum_moves(shuffled, original)
        print(result)
    except Exception as e:
        print(f"Error occurred: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
