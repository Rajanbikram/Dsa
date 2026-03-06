import itertools

# Brute-Force Implementation for Itinerary Planning
# Complexity: O(n!) - Suitable for small datasets (n <= 6)
def brute_force_itinerary(spots, max_time, max_budget):
    best_itinerary = None
    max_stops = -1
    min_cost = float('inf')

    # Permutes Python using itertools.permutations to create every possible order
    for permutation in itertools.permutations(spots):
        current_time = 0
        current_cost = 0
        stops_made = 0
        valid_itinerary = []

        # Performs time and budget-based filtering of each permutation
        for spot in permutation:
            if current_time + spot.time <= max_time and current_cost + spot.cost <= max_budget:
                current_time += spot.time
                current_cost += spot.cost
                stops_made += 1
                valid_itinerary.append(spot)
            else:
                # If a spot can't fit, we stop this specific sequence
                break

        # Chooses the permutation that has the largest number of stops being made
        # (and the least cost in case of a tie)
        if stops_made > max_stops:
            max_stops = stops_made
            best_itinerary = valid_itinerary
            min_cost = current_cost
        elif stops_made == max_stops:
            if current_cost < min_cost:
                best_itinerary = valid_itinerary
                min_cost = current_cost

    return best_itinerary, max_stops, min_cost