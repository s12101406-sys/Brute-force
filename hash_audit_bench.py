import argparse
import hashlib
import itertools
import string
import time
from typing import Iterator

try:
    import bcrypt  # type: ignore
except ImportError:  # Optional dependency for bcrypt verification
    bcrypt = None


def stream_wordlist(path: str | None) -> Iterator[str]:
    """Yield words one line at a time so large wordlists stay O(1) memory."""
    defaults = ["password", "123456", "admin", "welcome", "adwaith", "qwerty", "letmein"]
    if not path:
        yield from defaults
        return

    with open(path, "r", encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            word = line.strip()
            if word:
                yield word


def generate_mutations(word: str) -> Iterator[str]:
    """Yield case, leetspeak, and common suffix candidates lazily."""
    suffixes = ("", "2008", "123", "!")
    leet = (
        word.lower()
        .replace("a", "4")
        .replace("e", "3")
        .replace("i", "1")
        .replace("o", "0")
        .replace("s", "5")
    )
    bases = {word, word.lower(), word.capitalize(), word.upper(), leet, leet.capitalize()}
    for base in bases:
        for suffix in suffixes:
            yield f"{base}{suffix}"


def verify_candidate(candidate: str, algo: str, target: str) -> bool:
    """Verify a candidate guess against a formatted hash target."""
    data = candidate.encode("utf-8")

    if algo == "sha256":
        return hashlib.sha256(data).hexdigest() == target.lower()

    if algo == "pbkdf2":
        # Format: iterations:salt_hex:digest_hex
        iters_s, salt_hex, digest_hex = target.split(":")
        derived = hashlib.pbkdf2_hmac(
            "sha256", data, bytes.fromhex(salt_hex), int(iters_s)
        ).hex()
        return derived == digest_hex.lower()

    if algo == "bcrypt":
        if bcrypt is None:
            raise RuntimeError("Install 'bcrypt' to audit bcrypt hashes (pip install bcrypt).")
        return bcrypt.checkpw(data, target.encode("utf-8"))

    raise ValueError(f"Unsupported algorithm: {algo}")


def run_audit(
    target: str,
    algo: str,
    wordlist_path: str | None,
    max_brute_length: int,
    charset: str,
) -> None:
    seen: set[str] = set()
    attempts = 0
    start = time.perf_counter()

    def try_guess(guess: str, stage: str) -> bool:
        nonlocal attempts
        if guess in seen:
            return False
        seen.add(guess)
        attempts += 1

        if verify_candidate(guess, algo, target):
            elapsed = max(time.perf_counter() - start, 1e-9)
            rate = attempts / elapsed
            print(f"[MATCH] stage={stage} guess='{guess}' attempts={attempts} rate={rate:.1f} g/s elapsed={elapsed:.3f}s")
            return True
        return False

    # Stage 1: Streaming dictionary + mutations
    for word in stream_wordlist(wordlist_path):
        for candidate in generate_mutations(word):
            if try_guess(candidate, "dictionary"):
                return

    # Stage 2: Bounded brute-force fallback
    for length in range(1, max_brute_length + 1):
        for tup in itertools.product(charset, repeat=length):
            if try_guess("".join(tup), f"brute-L{length}"):
                return

    elapsed = max(time.perf_counter() - start, 1e-9)
    rate = attempts / elapsed
    print(f"[MISS] attempts={attempts} rate={rate:.1f} g/s elapsed={elapsed:.3f}s")


def make_sample_target(secret: str, algo: str) -> str:
    """Helper to generate local test vectors without hardcoding real credentials."""
    if algo == "sha256":
        return hashlib.sha256(secret.encode()).hexdigest()
    if algo == "pbkdf2":
        salt = b"\x01\x02\x03\x04\x05\x06\x07\x08"
        iters = 100_000
        digest = hashlib.pbkdf2_hmac("sha256", secret.encode(), salt, iters).hex()
        return f"{iters}:{salt.hex()}:{digest}"
    if algo == "bcrypt":
        if bcrypt is None:
            raise RuntimeError("Install 'bcrypt' to generate bcrypt sample hashes.")
        return bcrypt.hashpw(secret.encode(), bcrypt.gensalt(rounds=10)).decode()
    raise ValueError(algo)


def main() -> None:
    parser = argparse.ArgumentParser(description="Password Hash Auditing & KDF Benchmark")
    parser.add_argument("--algo", choices=["sha256", "pbkdf2", "bcrypt"], default="pbkdf2")
    parser.add_argument("--target", help="Target hash string (if omitted, hashes --demo-secret)")
    parser.add_argument("--demo-secret", default="Adwaith2008", help="Local secret for demo hash")
    parser.add_argument("--wordlist", help="Optional path to a .txt wordlist")
    parser.add_argument("--max-length", type=int, default=0, help="Brute-force max length (0 skips)")
    parser.add_argument(
        "--charset",
        default=string.ascii_lowercase + string.digits,
        help="Character pool for brute-force fallback",
    )
    args = parser.parse_args()

    target = args.target or make_sample_target(args.demo_secret, args.algo)
    print(f"Auditing algo={args.algo} max_brute_length={args.max_length}")
    run_audit(target, args.algo, args.wordlist, args.max_length, args.charset)


if __name__ == "__main__":
    main()