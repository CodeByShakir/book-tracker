# Book Tracker

An offline price-reporting tool for competitor book listings scraped from [`books.toscrape.com`](https://books.toscrape.com) across the **Travel**, **Mystery**, and **Science** categories. It stores clean structured book records in `books.json` and generates a repeatable summary report with `report.py`.

## Project structure

- `books.json` — 57 verified book records (`title`, `category`, `price`, `rating`, `in_stock`)
- `report.py` — Offline report generator (no network, Firecrawl, or LLM calls at runtime)
- `tests/test_report.py` — Unit tests covering calculations and missing-file error handling
- `CLAUDE.md` / `GEMINI.md` — Project brief and scraping rules

## Running the report

From the repository root (no API keys or external services needed):

```bash
uv run python report.py
```

Expected output summary:
- **Total books:** 57 (`Travel`: 11, `Mystery`: 32, `Science`: 14)
- **Overall average price:** £33.61 (`Travel`: £39.79, `Mystery`: £31.72, `Science`: £33.09)
- **Cheapest book:** *The Origin of Species* (£10.01)
- **5-star books:** 8

If `books.json` is missing or renamed, `report.py` prints an actionable message explaining how to restore or re-collect `books.json` and exits cleanly with no traceback.

## Running the tests

```bash
uv run pytest
```

Runs 6 unit tests in `tests/test_report.py` against synthetic book lists (including a dataset with zero 5-star books and missing-file handling).

## Collecting the data again

1. Set your Firecrawl API key in your shell environment only (never save it in repository files or commits):
   - Bash: `export FIRECRAWL_API_KEY="fc-your-key-here"`
   - PowerShell: `$env:FIRECRAWL_API_KEY = "fc-your-key-here"`
2. Configure the Firecrawl MCP server locally (`firecrawl-mcp`) in your coding agent (Antigravity or Claude Code) and follow the rules in `CLAUDE.md` / `GEMINI.md`:
   - **Map first:** Map `https://books.toscrape.com` to locate the category URLs (`Travel`, `Mystery`, `Science`). Do not crawl the whole site.
   - **Scrape all pages per category:** Fetch every page of `Travel` (`travel_2`), `Mystery` (`mystery_3` — page 1 and page 2), and `Science` (`science_22`) into `books.json`.
   - **Enforce schema & types:** Each entry must have `title` (full un-truncated string), `category` (string), `price` (float in GBP), `rating` (int 1–5), and `in_stock` (boolean).

## Data verification notes (Requirement 4)

All category counts and three spot-checked books per category were verified against the live pages on `books.toscrape.com`:

- **Counts verified:** `Travel` = 11 books, `Mystery` = 32 books (20 on page 1 + 12 on page 2), `Science` = 14 books; total = 57 books.
- **Spot checks (3 books per category):**
  - **Travel:**
    1. *It's Only the Himalayas* — `price`: `45.17`, `rating`: `2`, `in_stock`: `true`
    2. *Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond* — `price`: `49.43`, `rating`: `4`, `in_stock`: `true`
    3. *See America: A Celebration of Our National Parks & Treasured Sites* — `price`: `48.87`, `rating`: `3`, `in_stock`: `true`
  - **Mystery:**
    1. *Sharp Objects* — `price`: `47.82`, `rating`: `4`, `in_stock`: `true`
    2. *In a Dark, Dark Wood* — `price`: `19.63`, `rating`: `1`, `in_stock`: `true`
    3. *The Past Never Ends* — `price`: `56.5`, `rating`: `4`, `in_stock`: `true`
  - **Science:**
    1. *The Most Perfect Thing: Inside (and Outside) a Bird's Egg* — `price`: `42.96`, `rating`: `4`, `in_stock`: `true`
    2. *Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine* — `price`: `57.36`, `rating`: `5`, `in_stock`: `true`
    3. *Sorting the Beef from the Bull: The Science of Food Fraud Forensics* — `price`: `44.74`, `rating`: `4`, `in_stock`: `true`
- **Edge cases checked and fixed during collection:**
  1. **Pagination in Mystery:** Page 1 only lists 20 of 32 books; following the `next` link to `page-2.html` captures the remaining 12 books.
  2. **Truncated titles:** Visible `<a>` text on category cards cuts off long titles with `...`; extracting the `title` attribute of `<h3><a title="...">` preserves full titles (e.g., *Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine*).
  3. **CSS star ratings & currency symbols:** Ratings are encoded as `star-rating One..Five` CSS classes rather than text, and prices include `£` symbols; parsing converts them to integer `1–5` ratings and numeric `float` prices.
