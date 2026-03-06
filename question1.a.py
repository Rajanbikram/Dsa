import math

def max_points_on_line(points):
    n = len(points)
    if n <= 2:
        return n

    max_overall = 0

    # Iterate through each point as a reference point
    for i in range(n):
        slopes = {}
        duplicate_points = 1
        current_max = 0
        
        for j in range(i + 1, n):
            x1, y1 = points[i]
            x2, y2 = points[j]

            # Calculate differences
            dx = x2 - x1
            dy = y2 - y1

            # Case 1: Same points (if the dataset has duplicates)
            if dx == 0 and dy == 0:
                duplicate_points += 1
                continue

            # Case 2: Use GCD to simplify the slope (prevents float precision issues)
            common_divisor = math.gcd(dx, dy)
            dx //= common_divisor
            dy //= common_divisor

            # Represent slope as a tuple (dy, dx)
            slope = (dy, dx)

            # Record frequency in dictionary
            slopes[slope] = slopes.get(slope, 0) + 1
            current_max = max(current_max, slopes[slope])

        # Update the global maximum
        max_overall = max(max_overall, current_max + duplicate_points)

    return max_overall

# --- Testing the code with an example ---
# Households at (1,1), (2,2), (3,3), (1,2)
customer_locations = [(1, 1), (2, 2), (3, 3), (1, 2)]
result = max_points_on_line(customer_locations)

print(f"The maximum number of customers on a single straight line is: {result}")