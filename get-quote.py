import argparse
from pathlib import Path
from secrets import SystemRandom


def main():
    parser = argparse.ArgumentParser(description="Print random quotes from the bundled collection.")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of distinct quotes")
    parser.add_argument("--contains", default="", help="Case-insensitive search term")
    args = parser.parse_args()
    if not 1 <= args.count <= 100:
        parser.error("count must be between 1 and 100")
    try:
        quotes = list(dict.fromkeys(line.strip() for line in Path(__file__).with_name("quotes.txt").read_text(encoding="utf-8").splitlines() if line.strip()))
    except (OSError, UnicodeError):
        parser.exit(1, "Unable to read quotes.txt.\n")
    quotes = [quote for quote in quotes if args.contains.casefold() in quote.casefold()]
    if not quotes:
        parser.exit(1, "No matching quotes.\n")
    for quote in SystemRandom().sample(quotes, min(args.count, len(quotes))):
        print(quote)


if __name__ == "__main__":
    main()
