import math

class HydropowerPlant:
    def __init__(self, energy_value):
        self.energy = energy_value
        self.left = None
        self.right = None

class PowerOptimizer:
    def __init__(self):
        self.max_net_power = -math.inf

    def calculate_max_generation(self, plant):
        if not plant:
            return 0
        
        # Calculate gains from downstream branches
        # Discard negative gains (environmental/financial costs)
        left_gain = max(self.calculate_max_generation(plant.left), 0)
        right_gain = max(self.calculate_max_generation(plant.right), 0)
        
        # Calculate net power if current plant is the turning point
        current_path_sum = plant.energy + left_gain + right_gain
        
        # Update the global maximum observed net power
        self.max_net_power = max(self.max_net_power, current_path_sum)
        
        # Return the maximum power extendable to the upstream parent
        return plant.energy + max(left_gain, right_gain)

# --- Example Execution ---
# Define the cascade structure
root = HydropowerPlant(10)
root.left = HydropowerPlant(5)
root.right = HydropowerPlant(15)
root.right.left = HydropowerPlant(-5) # High cost plant
root.right.right = HydropowerPlant(20)

optimizer = PowerOptimizer()
optimizer.calculate_max_generation(root)

print(f"Maximum Net Power Generation: {optimizer.max_net_power}")