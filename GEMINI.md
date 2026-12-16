# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server (or local verified scraper) and reports on prices.

## Common commands
- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Rules
- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.
