
import itertools
import string
import time
from tqdm import tqdm


def advanced_dictionary_attack(target_secret: str, dictionary_list: list[str]) -> str | None:
    """
    Checks common words and generates basic case, year-suffix,
    and leetspeak variations to find fast matches.
    """
    print("Stage 1: Starting Advanced Dictionary Attack...")
    tested_mutations: set[str] = set()
    common_suffixes = ("", "2008", "123", "!")

    for word in dictionary_list:
        base_variants = [
            word,
            word.lower(),
            word.capitalize(),
            word.upper(),
        ]

        leet_lower = (
            word.lower()
            .replace("a", "4")
            .replace("e", "3")
            .replace("i", "1")
            .replace("o", "0")
            .replace("s", "5")
        )
        base_variants.extend([leet_lower, leet_lower.capitalize()])

        mutations = [
            f"{variant}{suffix}"
            for variant in base_variants
            for suffix in common_suffixes
        ]

        for mutation in mutations:
            if mutation in tested_mutations:
                continue
            tested_mutations.add(mutation)

            if mutation == target_secret:
                return mutation

    return None


def brute_force_fallback(target_secret: str, max_length: int = 4) -> tuple[str | None, int]:
    """
    Exhaustive brute-force fallback across lengths 1..max_length.
    """
    print("\nStage 2: Dictionary exhausted. Switching to Pure Brute-Force...")

    character_pool = string.ascii_letters + string.digits + string.punctuation
    print(f"Character pool size: {len(character_pool)} characters\n")

    attempts = 0

    for length in range(1, max_length + 1):
        total_combinations = len(character_pool) ** length

        iterator = itertools.product(character_pool, repeat=length)
        for guess_tuple in tqdm(iterator, total=total_combinations, desc=f"Length {length}"):
            attempts += 1
            guess = "".join(guess_tuple)

            if guess == target_secret:
                return guess, attempts

    return None, attempts


def crack_secret(target_secret: str, max_brute_length: int = 2) -> None:
    """Coordinates dictionary mutations first, then brute-force fallback."""
    common_words = ["password", "123456", "admin", "welcome", "adwaith", "qwerty"]

    start_time = time.time()

    dict_result = advanced_dictionary_attack(target_secret, common_words)
    if dict_result is not None:
        duration = time.time() - start_time
        print(f"\nSuccess! Found via Dictionary Attack: '{dict_result}'")
        print(f"Time taken: {duration:.4f} seconds")
        return

    brute_result, total_attempts = brute_force_fallback(target_secret, max_brute_length)
    duration = time.time() - start_time

    if brute_result is not None:
        print(f"\nSuccess! Found via Brute-Force: '{brute_result}'")
        print(f"Total brute-force attempts: {total_attempts}")
        print(f"Time taken: {duration:.4f} seconds")
    else:
        print(f"\nFailed to find the secret within {max_brute_length} characters.")


if __name__ == "__main__":
    SECRET_CODE = "A1"
    MAX_GUESS_LENGTH = 2
    crack_secret(SECRET_CODE, MAX_GUESS_LENGTH)
