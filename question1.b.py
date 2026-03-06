def get_all_sentences(s, word_dict):
    # Convert list to a set for faster lookup
    word_set = set(word_dict)
    # Dictionary to store already calculated results (Memoization)
    memo = {}

    def solve(current_str):
        # If we already calculated the result for this string, return it
        if current_str in memo:
            return memo[current_str]
        
        # Base case: if the string is empty, we found a valid path
        if not current_str:
            return [""]

        valid_sentences = []

        # Try every possible split point
        for i in range(1, len(current_str) + 1):
            prefix = current_str[:i]
            
            # Check if the prefix is a valid keyword
            if prefix in word_set:
                # Recursively solve for the remaining part of the string
                remaining_part = current_str[i:]
                sub_results = solve(remaining_part)
                
                # Combine the prefix with all valid results from the remaining part
                for sub in sub_results:
                    if sub == "":
                        valid_sentences.append(prefix)
                    else:
                        valid_sentences.append(prefix + " " + sub)
        
        # Save to memo before returning
        memo[current_str] = valid_sentences
        return valid_sentences

    return solve(s)

# --- Test Case ---
search_query = "catsanddog"
keywords = ["cat", "cats", "and", "sand", "dog"]

result = get_all_sentences(search_query, keywords)
print("Possible valid sentences found:")
for sentence in result:
    print(f"-> {sentence}")