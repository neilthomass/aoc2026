#!/usr/bin/env python3
import os
import re
import sys
from getpass import getpass
from pathlib import Path
from tempfile import NamedTemporaryFile

import requests

YEAR = 2026
ROOT = Path(__file__).resolve().parent


def session_cookie(env_file):
    token = os.getenv("AOC_SESSION")
    contents = ""
    assignment = re.compile(r"^AOC_SESSION=([^\r\n]*)", re.MULTILINE)
    if not token and env_file.exists():
        contents = env_file.read_text()
        match = assignment.search(contents)
        token = match[1].strip() if match else None
    prompted = not token
    token = (token or getpass("AoC session cookie (hidden): ")).strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", token):
        raise ValueError("Enter the session cookie value by itself.")
    if prompted:
        entry = f"AOC_SESSION={token}"
        if assignment.search(contents):
            contents = assignment.sub(entry, contents)
        else:
            if contents and not contents.endswith("\n"):
                contents += "\n"
            contents += entry + "\n"
        with NamedTemporaryFile(mode="w", dir=env_file.parent, delete=False) as temp:
            try:
                temp.write(contents)
                temp.close()
                os.replace(temp.name, env_file)
            finally:
                Path(temp.name).unlink(missing_ok=True)
    return token


def fetch():
    saved = existing = 0
    stop_reason = ""
    env_file = ROOT / ".env"
    for day in range(1, 32):
        target = ROOT / f"day{day:02}" / "input.txt"
        if target.is_file():
            existing += 1
            continue
        token = session_cookie(env_file)
        response = requests.get(f"https://adventofcode.com/{YEAR}/day/{day}/input",
                                cookies={"session": token}, timeout=20, allow_redirects=False,
                                headers={"User-Agent": "github.com/neilthomass/aoc2026 input downloader"})
        if response.status_code == 404:
            break
        response.raise_for_status()
        if not response.headers.get("Content-Type", "").startswith("text/plain") or not response.content or response.is_redirect:
            raise ValueError(f"Day {day} returned no puzzle input. Check your session cookie.")

        target.parent.mkdir(exist_ok=True)
        with NamedTemporaryFile(dir=target.parent) as temp:
            temp.write(response.content)
            temp.flush()
            try:
                os.link(temp.name, target)
                saved += 1
            except FileExistsError:
                if not target.is_file():
                    raise
                existing += 1
    print(f"AoC {YEAR} inputs — {saved} downloaded, {existing} already saved.")


if __name__ == "__main__":
    try:
        fetch()
    except (EOFError, OSError, ValueError, requests.RequestException) as error:
        sys.exit(f"Could not fetch input: {error}")
        