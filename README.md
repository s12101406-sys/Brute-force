# Hash Audit Bench

A lightweight Python **password hash auditing and KDF benchmark tool** built to demonstrate how dictionary mutations, brute-force fallbacks, and modern key derivation functions (KDFs) behave under real computational constraints.

Rather than comparing plaintext strings, this tool audits cryptographic hashes and reports throughput (`guesses/sec`), elapsed time, and attempt counts—making the practical difference between fast hashes (`SHA-256`) and slow/salted KDFs (`PBKDF2`, `bcrypt`) easy to measure locally.

## Features

- **Multi-algorithm verification:** Supports `sha256`, salted `pbkdf2` (`PBKDF2-HMAC-SHA256`), and `bcrypt` (optional dependency).
- **Streaming wordlist engine:** Reads large `.txt` wordlists line-by-line via Python generators for $O(1)$ memory overhead.
- **Lazy mutation rules:** Generates case variations, leetspeak substitutions, and common suffixes on the fly with deduplication.
- **Bounded brute-force fallback:** Configurable `--max-length` and `--charset` using `itertools.product` (set `--max-length 0` to run dictionary-only audits).
- **CLI benchmarking:** Built with `argparse` and `time.perf_counter()` for reproducible local tests.

## Requirements

- Python 3.10+
- Optional: `bcrypt` (required only when auditing `bcrypt` hashes)

```bash
pip install bcrypt
Quick Start
1) Run a self-contained demo audit using the default PBKDF2 target (100,000 iterations):
python hash_audit_bench.py --algo pbkdf2 --demo-secret "Adwaith2008"

2) Compare against fast unsalted SHA-256:
python hash_audit_bench.py --algo sha256 --demo-secret "Adwaith2008"

3) Audit a custom wordlist and enable a short brute-force fallback:
python hash_audit_bench.py \
  --algo sha256 \
  --wordlist ./wordlists/common.txt \
  --max-length 3
4) Audit an explicit hash target:
# PBKDF2 format: iterations:salt_hex:digest_hex
python hash_audit_bench.py \
  --algo pbkdf2 \
  --target "100000:0102030405060708:<digest_hex>"
  
