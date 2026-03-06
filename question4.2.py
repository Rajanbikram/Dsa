def allocate_resources(demands, sources):
    # Sort sources by cost (Cheapest -> Costliest)
    sorted_sources = sorted(sources, key=lambda x: x['cost'])
    
    allocation_table = []
    total_cost = 0
    
    for district, demand in demands.items():
        remaining = demand
        row = {"District": district, "Solar": 0, "Hydro": 0, "Diesel": 0, "Total": 0}
        
        for source in sorted_sources:
            if remaining <= 0: break
            
            # Allocate available capacity
            supply = min(remaining, source["capacity"])
            source["capacity"] -= supply
            remaining -= supply
            
            # Update records
            row[source["name"]] = supply
            total_cost += (supply * source["cost"])
            
        row["Total"] = demand - remaining
        allocation_table.append(row)
        
    return allocation_table, total_cost