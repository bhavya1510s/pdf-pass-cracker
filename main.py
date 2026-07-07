import sys
import pypdf
import itertools
import string
import multiprocessing
import os
import argparse
from tqdm import tqdm

CHUNK_SIZE = 1000

def try_chunk(args):
    input_file, passwords = args
    reader = pypdf.PdfReader(input_file)
    for pw in passwords:
        if reader.decrypt(pw) != 0:
            return pw
    return None

def generate_chunks(chars, length, chunk_size):
    chunk = []
    for combo in itertools.product(chars, repeat=length):
        chunk.append("".join(combo))
        if len(chunk) == chunk_size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk

def crack_pdf(input_file, min_length, max_length, chars, cores=None):
    if not cores:
        cores = multiprocessing.cpu_count()

    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Could not find the file: '{input_file}'")

    reader = pypdf.PdfReader(input_file)
    if not reader.is_encrypted:
        print("  ℹ️  This PDF is not password-protected. Nothing to crack!")
        return None

    total_combos = sum(len(chars) ** l for l in range(min_length, max_length + 1))

    print("─" * 57)
    print("  SUMMARY — Brute Force Strategy")
    print("─" * 57)
    print(f"  File            : {input_file}")
    print(f"  Charset size    : {len(chars)} unique characters")
    print(f"  Length range    : {min_length} to {max_length} characters")
    print(f"  Total combos    : {total_combos:,} possible passwords")
    print(f"  CPU cores       : {cores} (running in parallel)")
    print()

    found = None

    with tqdm(total=total_combos, unit="pw", unit_scale=True, dynamic_ncols=True,
              bar_format="  🔑 {desc} |{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]") as bar:

        with multiprocessing.Pool(processes=cores) as pool:
            for length in range(min_length, max_length + 1):
                bar.set_description(f"len {length}")

                chunk_gen = generate_chunks(chars, length, CHUNK_SIZE)
                results = pool.imap_unordered(try_chunk, ((input_file, c) for c in chunk_gen))

                for result in results:
                    bar.update(CHUNK_SIZE)

                    if result is not None:
                        found = result
                        pool.terminate()
                        break

                if found:
                    break

    return found

def get_interactive_inputs():
    print("─" * 57)
    print("  SETUP — Tell us about the password you're looking for")
    print("─" * 57)
    print()

    input_file  = input("  📄 PDF file path          : ").strip()
    min_length  = int(input("  🔢 Minimum password length: ").strip())
    max_length  = int(input("  🔢 Maximum password length: ").strip())
    print()
    print("  Which characters should we try?")
    use_numbers = input("  Include numbers  0-9  (y/n): ").strip().lower() == "y"
    use_letters = input("  Include letters  a-Z  (y/n): ").strip().lower() == "y"
    use_special = input("  Include special  !@#  (y/n): ").strip().lower() == "y"

    chars = ""
    if use_numbers: chars += string.digits
    if use_letters: chars += string.ascii_letters
    if use_special: chars += string.punctuation

    return input_file, min_length, max_length, chars

def main():
    if sys.stdout.encoding.lower() != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')

    parser = argparse.ArgumentParser(description="PDF Password Cracker - Multiprocessing tool to brute force PDF passwords")
    parser.add_argument("-f", "--file", type=str, help="📄 PDF file path")
    parser.add_argument("--min", type=int, help="🔢 Minimum password length")
    parser.add_argument("--max", type=int, help="🔢 Maximum password length")
    parser.add_argument("--numbers", action="store_true", help="Include numbers (0-9)")
    parser.add_argument("--letters", action="store_true", help="Include letters (a-Z)")
    parser.add_argument("--special", action="store_true", help="Include special characters (!@#...)")
    parser.add_argument("--cores", type=int, help="Number of CPU cores to use")

    args = parser.parse_args()

    print()
    print("╔═══════════════════════════════════════════════════════╗")
    print("║         PDF Password Cracker — Educational Tool       ║")
    print("║              For Academic Use Only                    ║")
    print("╚═══════════════════════════════════════════════════════╝")
    print()

    if len(sys.argv) == 1:
        input_file, min_length, max_length, chars = get_interactive_inputs()
    else:
        if not args.file or args.min is None or args.max is None:
            parser.error("Must provide --file, --min, and --max if using CLI arguments.")
        input_file = args.file
        min_length = args.min
        max_length = args.max
        chars = ""
        if args.numbers: chars += string.digits
        if args.letters: chars += string.ascii_letters
        if args.special: chars += string.punctuation

    if not chars:
        print("  ❌ You didn't select any character type. Please pick at least one.")
        sys.exit(1)

    try:
        found_password = crack_pdf(input_file, min_length, max_length, chars, args.cores)
    except Exception as e:
        print(f"  ❌ Error: {e}")
        sys.exit(1)

    print()
    print("═" * 57)
    print("  RESULT")
    print("═" * 57)
    print()

    if found_password:
        print(f"  🎉 Password cracked successfully!")
        print()
        print(f"  🔓 Password        : '{found_password}'")
    else:
        print("  ❌ Password not found.")
        print()
        print("  Possible reasons:")
        print("   • The password is longer than your max length setting")
        print("   • It uses character types you didn't select")
        print("   • Try again with a wider range or more character types")

    print()
    print("═" * 57)
    print()

if __name__ == "__main__":
    main()
