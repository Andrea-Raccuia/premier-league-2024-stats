# Premier League 2024/25 — Stats Analysis

A Python script that processes Premier League 2024/25 match data and generates visual standings charts.

## What it does

- Calculates total points for each team (3 for a win, 1 for a draw)
- Computes goals scored and conceded across home and away matches
- Identifies best/worst attack and defence
- Generates three bar charts:
  - League standings
  - Goals scored
  - Goals conceded

## Requirements

- Python 3.x
- pandas
- numpy
- matplotlib

Install dependencies:
```bash
pip install pandas numpy matplotlib
```

## Usage

Place `fixtures.csv` in the same folder as the script, then run:
```bash
python analysis.py
```

## Dataset

The script expects a CSV file with the following columns:

| Column | Description |
|---|---|
| `Home` | Home team name |
| `Away` | Away team name |
| `HomeScore` | Goals scored by the home team |
| `AwayScore` | Goals scored by the away team |

You can download match fixtures from [football-data.co.uk](https://www.football-data.co.uk/).

## Charts

Bar colors follow this scheme:
- 🥇 Gold — 1st place
- 🥈 Silver — 2nd place  
- 🥉 Bronze — 3rd place
- 🔴 Red — relegated teams (bottom 3)
- 🔵 Blue — all other teams
