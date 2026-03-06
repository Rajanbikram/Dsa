def check_tolerance(supplied, target):
    min_supply = 0.9 * target
    max_supply = 1.1 * target
    return min_supply <= supplied <= max_supply

# Usage example
status = check_tolerance(24, 25) # Returns True if 24kWh is within range of 25kWh