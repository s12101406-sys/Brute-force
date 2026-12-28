# import itertools
# import string
# import time

# def brute_force_advanced(target_secret, max_length=4):
#     """
#     Attempts to guess a secret string by trying every possible combination
#     of letters, digits, and special characters up to a maximum length.
#     """
#     # Define the character pool: lowercase + uppercase + digits + punctuation
#     # Punctuation includes characters like !, @, #, $, %, etc.
#     character_pool = string.ascii_letters + string.digits + string.punctuation
    
#     print(f"Target to crack: '{target_secret}'")
#     print(f"Character pool size: {len(character_pool)} characters\n")
    
#     start_time = time.time()
#     attempts = 0

#     # Try combinations of length 1, then length 2, up to max_length
#     for length in range(1, max_length + 1):
#         print(f"--- Testing all combinations of length {length} ---")
        
#         # itertools.product generates all possible combinations (with repetition)
#         for guess_tuple in itertools.product(character_pool, repeat=length):
#             attempts += 1
            
#             # Join the tuple of characters into a single string
#             guess = "".join(guess_tuple)
            
#             # Check if the guess matches the secret
#             if guess == target_secret:
#                 end_time = time.time()
#                 duration = end_time - start_time
#                 print(f"\n🎉 Success! Found the match: '{guess}'")
#                 print(f"Total attempts: {attempts}")
#                 print(f"Time taken: {duration:.4f} seconds")
#                 return guess

#     print(f"\n❌ Failed to find the secret within {max_length} characters.")
#     return None

# # --- Example Usage ---
# # WARNING: Keep the secret short (1-4 characters) for testing, 
# # as adding special characters makes the number of possibilities explode exponentially!
# SECRET_CODE = "Adwaith1"  
# MAX_GUESS_LENGTH = 10

# brute_force_advanced(SECRET_CODE, MAX_GUESS_LENGTH)

# 2nd

import itertools
import string
import time
from tqdm import tqdm  # 1. Imported at the top

def brute_force_advanced(target_secret, max_length=4):
    character_pool = string.ascii_letters + string.digits + string.punctuation
    
    print(f"Target to crack: '{target_secret}'")
    print(f"Character pool size: {len(character_pool)} characters\n")
    
    start_time = time.time()
    attempts = 0

    for length in range(1, max_length + 1):
        print(f"\n--- Testing all combinations of length {length} ---")
        
        # Calculate total combinations for this specific length so tqdm can show a % bar
        total_combinations = len(character_pool) ** length
        
        # 2. Wrapped the itertools loop with tqdm
        for guess_tuple in tqdm(itertools.product(character_pool, repeat=length), total=total_combinations, desc=f"Length {length}"):
            attempts += 1
            guess = "".join(guess_tuple)
            
            if guess == target_secret:
                end_time = time.time()
                duration = end_time - start_time
                print(f"\n\n🎉 Success! Found the match: '{guess}'")
                print(f"Total attempts: {attempts}")
                print(f"Time taken: {duration:.4f} seconds")
                return guess

    print(f"\n❌ Failed to find the secret within {max_length} characters.")
    return None

# --- Example Usage ---
SECRET_CODE = "Ab1!"  # Kept short so you can see the progress bar finish quickly!
MAX_GUESS_LENGTH = 4

brute_force_advanced(SECRET_CODE, MAX_GUESS_LENGTH)



# 3rd  


import itertools
import string
import time
from tqdm import tqdm  # Keeps your cool progress bar active!

# ==========================================
# STAGE 1: DICTIONARY COMPONENT
# ==========================================
def advanced_dictionary_attack(target_secret, dictionary_list):
    """
    Checks a list of common words and automatically generates 
    variations (capitalization, leetspeak) to find smart matches.
    """
    print("🚀 Stage 1: Starting Advanced Dictionary Attack...")
    tested_mutations = set()

    for word in dictionary_list:
        # Generate common human variations
        mutations = [
            word,               # as-is (e.g., "adwaith")
            word.lower(),       # lowercase
            word.capitalize(),  # Capitalized (e.g., "Adwaith")
            word.upper(), # UPPERCASE
                  2008
        ]
        
        # Leetspeak replacements (e.g., 'a' -> '4', 'i' -> '1')
        leet_version = word.lower().replace('a', '4').replace('e', '3').replace('i', '1').replace('o', '0').replace('s', '5')
        mutations.append(leet_version)
        mutations.append(leet_version.capitalize())

        # Test each variation
        for mutation in mutations:
            if mutation in tested_mutations:
                continue
            tested_mutations.add(mutation)

            if mutation == target_secret:
                return mutation
    return None

# ==========================================
# STAGE 2: BRUTE FORCE COMPONENT (Your Logic)
# ==========================================
def brute_force_fallback(target_secret, max_length=4):
    """
    Your original optimized brute-force logic acting as the ultimate fallback.
    """
    print("\n🛑 Stage 2: Dictionary exhausted. Switching to Pure Brute-Force...")
    
    character_pool = string.ascii_letters + string.digits + string.punctuation
    print(f"Character pool size: {len(character_pool)} characters\n")
    
    attempts = 0

    for length in range(1, max_length + 1):
        total_combinations = len(character_pool) ** length
        
        for guess_tuple in tqdm(itertools.product(character_pool, repeat=length), total=total_combinations, desc=f"Length {length}"):
            attempts += 1
            guess = "".join(guess_tuple)
            
            if guess == target_secret:
                return guess, attempts
                
    return None, attempts

# ==========================================
# ORCHESTRATION
# ==========================================
def crack_secret(target_secret, max_brute_length=4):
    """Coordinates both stages smoothly."""
    # A small mock list. In a real script, you could read this from a .txt file
    common_words = ["password", "123456", "admin", "welcome", "adwaith", "qwerty"]
    
    start_time = time.time()
    
    # 1. Run the rapid dictionary check
    dict_result = advanced_dictionary_attack(target_secret, common_words)
    
    if dict_result:
        duration = time.time() - start_time
        print(f"\n🎉 Success! Found via Dictionary Attack: '{dict_result}'")
        print(f"Time taken: {duration:.4f} seconds")
        return

    # 2. If dictionary misses, run the intensive brute force
    brute_result, total_attempts = brute_force_fallback(target_secret, max_brute_length)
    
    duration = time.time() - start_time
    if brute_result:
        print(f"\n🎉 Success! Found via Brute-Force: '{brute_result}'")
        print(f"Total brute-force attempts: {total_attempts}")
        print(f"Time taken: {duration:.4f} seconds")
    else:
        print(f"\n❌ Failed to find the secret within {max_brute_length} characters.")

# --- Execution ---
SECRET_CODE = "A1"
MAX_GUESS_LENGTH = 2

crack_secret(SECRET_CODE, MAX_GUESS_LENGTH)