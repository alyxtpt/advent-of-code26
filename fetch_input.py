import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

SESSION = os.getenv("AOC_SESSION")
YEAR, DAY = 2026, 1
URL = f"https://adventofcode.com/{YEAR}/day/{DAY}/input"
FILE = Path(f"inputs/day{DAY:02d}.txt")

if not FILE.exists():
    FILE.parent.mkdir(exist_ok=True)
    r = requests.get(URL, cookies={"session": SESSION})
    r.raise_for_status()
    FILE.write_text(r.text)
    print(f"Saved to {FILE}")
