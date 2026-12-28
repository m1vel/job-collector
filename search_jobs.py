from contextlib import closing
import sqlite3 as sq
from pathlib import Path


def find_jobs(keyword: str, remote_only: bool = False, limit: int = 20) -> list:
    with closing(sq.connect(Path(__file__).resolve().parent / 'jobs.db')) as con:
        with con:
            cur = con.cursor()
            if remote_only:
                cur.execute("SELECT title, company_name, location, url FROM jobs WHERE title LIKE ? AND remote == 'True' ORDER BY last_seen DESC LIMIT ?", (f"%{keyword}%", limit))
            else:
                cur.execute("SELECT title, company_name, location, url FROM jobs WHERE title LIKE ? ORDER BY last_seen DESC LIMIT ?", (f"%{keyword}%", limit))
            return cur.fetchall()
