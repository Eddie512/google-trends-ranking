# Google Trends Ranking

Rank Google Trends keywords by US state (or any region) to find out what's most popular where. This tool powers data-driven pages like **"Most Popular NFL Team by State"**, **"Most Popular Soda by State"**, **"Most Popular Book by State"**, and more.

## How It Works

Google Trends only lets you compare 5 keywords at a time. This script works around that limitation by:

1. Picking a **comparison keyword** as a baseline (e.g. "School" for NFL teams)
2. Querying Google Trends in batches of 4 keywords + the comparison keyword
3. Dropping the comparison keyword from results so all keywords are scored on the same relative scale
4. Merging all batches into a single dataset and ranking the top keywords per region

The output is a CSV where each row is a US state and the columns are the top-ranked keywords for that state.

## Pre-built Keyword Sets

The project includes ready-to-use keyword sets in `keywords.py`:

- **NFL Teams** — all 32 teams
- **Soda Brands** — Coca-Cola, Pepsi, Dr Pepper, etc.
- **Netflix Series** — trending shows
- **Books** — popular novels
- **Video Games** — top titles
- **Soccer (MLS)** — all MLS clubs
- **Patriotic Movies** — classic American films
- **Banks** — major US banks and credit unions
- **TV Shows** — popular sitcoms and comedies

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install pytrends pandas "urllib3<2"
```

> **Note:** `urllib3<2` is required for compatibility with the current version of pytrends.

## Usage

```python
from google_trends_api import run
from keywords import nfl_keywords

run(nfl_keywords, output_file='results/nfl-keywords.csv')
```

You can customize the run with optional parameters:

```python
run(
    nfl_keywords,
    top_n=5,                       # number of top keywords per region (default: 8)
    output_file='results/nfl.csv', # output file path
    geo='US',                      # region (default: US)
    timeframe='today 3-m',         # time range (default: last 3 months)
)
```

## Adding Your Own Keywords

Create a keyword dictionary in `keywords.py`:

```python
my_keywords = {
    'comparison_keyword': 'SomeBaseline',
    'keyword_codes': ['/m/abc123', '/m/def456', ...],
    'keyword_names': ['Item A', 'Item B', ...],
}
```

Keyword codes can be found on [Google Trends](https://trends.google.com) — search for a topic and grab the code from the URL or use the autocomplete suggestions.

## Output

Results are saved to the `results/` folder as CSV files:

```
Region,Keyword 1,Keyword 2,Keyword 3,...
Alabama,Dallas Cowboys,Kansas City Chiefs,New England Patriots,...
Alaska,Dallas Cowboys,Kansas City Chiefs,New England Patriots,...
Arizona,Chicago Bears,Seattle Seahawks,New England Patriots,...
```
