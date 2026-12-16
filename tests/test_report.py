"""Unit tests for report.py using synthetic book data."""

from pathlib import Path

import report

SAMPLE_BOOKS = [
    {
        "title": "Mountain Trails",
        "category": "Travel",
        "price": 30.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "Hidden Clues",
        "category": "Mystery",
        "price": 12.50,
        "rating": 3,
        "in_stock": True,
    },
    {
        "title": "Atomic Matter",
        "category": "Science",
        "price": 17.50,
        "rating": 5,
        "in_stock": False,
    },
    {
        "title": "Deep Space",
        "category": "Science",
        "price": 20.00,
        "rating": 4,
        "in_stock": True,
    },
]


def test_average_price() -> None:
    assert report.average_price(SAMPLE_BOOKS) == 20.00
    assert report.average_price([]) == 0.0


def test_cheapest_book() -> None:
    cheapest = report.cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "Hidden Clues"
    assert cheapest["price"] == 12.50
    assert report.cheapest_book([]) is None


def test_count_five_star() -> None:
    assert report.count_five_star(SAMPLE_BOOKS) == 2


def test_count_five_star_none() -> None:
    no_five_star = [
        {"title": "Book A", "category": "Travel", "price": 15.0, "rating": 4, "in_stock": True},
        {"title": "Book B", "category": "Mystery", "price": 25.0, "rating": 2, "in_stock": True},
    ]
    assert report.count_five_star(no_five_star) == 0


def test_category_summary() -> None:
    summary = report.category_summary(SAMPLE_BOOKS)
    assert summary["Travel"] == {"count": 1, "average_price": 30.00}
    assert summary["Mystery"] == {"count": 1, "average_price": 12.50}
    assert summary["Science"] == {"count": 2, "average_price": 18.75}


def test_missing_books_file_prints_message_without_traceback(
    tmp_path: Path, capsys
) -> None:
    missing_path = tmp_path / "books.json"
    exit_code = report.main(missing_path)
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "books.json" in captured.out
    assert "Traceback" not in captured.out
    assert "Traceback" not in captured.err
