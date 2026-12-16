"""Offline price report for books.json scraped from books.toscrape.com."""

from __future__ import annotations

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "books.json"


def load_books(path: Path = DATA_FILE) -> list[dict]:
    """Load book records from a JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def average_price(books: list[dict]) -> float:
    """Return the mean price in pounds for a list of books (0.0 if empty)."""
    if not books:
        return 0.0
    return sum(book["price"] for book in books) / len(books)


def cheapest_book(books: list[dict]) -> dict | None:
    """Return the book dict with the lowest price, or None if the list is empty."""
    if not books:
        return None
    return min(books, key=lambda book: book["price"])


def count_five_star(books: list[dict]) -> int:
    """Return how many books have a 5-star rating."""
    return sum(1 for book in books if book["rating"] == 5)


def category_summary(books: list[dict]) -> dict[str, dict[str, int | float]]:
    """Return count and average price per category, preserving first-seen order."""
    grouped: dict[str, list[dict]] = {}
    for book in books:
        grouped.setdefault(book["category"], []).append(book)

    return {
        category: {
            "count": len(items),
            "average_price": average_price(items),
        }
        for category, items in grouped.items()
    }


def format_report(books: list[dict]) -> str:
    """Format the full price summary report as human-readable text."""
    total = len(books)
    overall_avg = average_price(books)
    cheapest = cheapest_book(books)
    five_star = count_five_star(books)
    categories = category_summary(books)

    lines = [
        "Book Price Report",
        "=================",
        f"Total books:   {total}",
        f"Average price: £{overall_avg:.2f}",
    ]

    if cheapest is not None:
        lines.append(f"Cheapest book: {cheapest['title']} (£{cheapest['price']:.2f})")
    else:
        lines.append("Cheapest book: N/A")

    lines.append(f"5-star books:  {five_star}")
    lines.append("")
    lines.append("By category:")
    for category, stats in categories.items():
        lines.append(
            f"  - {category}: {stats['count']} books, avg £{stats['average_price']:.2f}"
        )

    return "\n".join(lines)


def main(data_path: Path = DATA_FILE) -> int:
    """Load books data and print the report, handling missing or invalid files cleanly."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        books = load_books(data_path)
    except FileNotFoundError:
        print(
            f"Error: '{data_path.name}' was not found at {data_path}.\n"
            "Restore books.json or re-scrape the Travel, Mystery, and Science categories "
            "from books.toscrape.com before running the report again."
        )
        return 1
    except json.JSONDecodeError as exc:
        print(
            f"Error: '{data_path.name}' does not contain valid JSON ({exc.msg}).\n"
            "Fix or re-collect books.json and run the report again."
        )
        return 1

    print(format_report(books))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
