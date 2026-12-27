import sqlite3 as sq
from pathlib import Path
from helper import get_time
from contextlib import closing


path_to_db = Path(__file__).resolve().parent / "jobs.db"

def init_db() -> None:
    #This function initialize database
    with closing(sq.connect(path_to_db)) as con:
        with con:
            cur = con.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company_name TEXT,
                location TEXT DEFAULT Undefined,
                remote TEXT,
                url TEXT NOT NULL UNIQUE,
                source TEXT,
                first_seen TEXT NOT NULL,
                last_seen TEXT NOT NULL
                )""")

#def write_to_db_full(title: str, company_name: str, location: str,
#                    remote: str, url: str, source: str) -> int | None:
#    #This function needs to write data to database
#    with closing(sq.connect(path_to_db)) as con:
#        with con:
#            time = get_time()
#            cur = con.cursor()
#            cur.execute("""INSERT INTO jobs (title, company_name, location, remote, url, source, first_seen, last_seen) 
#                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#                        ON CONFLICT(url) DO UPDATE SET
#                        last_seen = ?""", (title, company_name, location, remote, url, source, time, time, time)
#            )
#            return cur.lastrowid

def save_jobs(jobs: list) -> list:
    #This function helps to save json file to database
    with closing(sq.connect(path_to_db)) as con:
            with con:
                time = get_time()
                cur = con.cursor()
                cnt_not_saved_jobs = 0
                cnt_saved_jobs = 0
                for i in jobs:
                    title = i["title"]
                    company_name = i["company_name"]
                    location = i["location"]
                    remote = str(i["remote"])
                    url = i["url"]
                    source = i["source"]
                    cur.execute("""INSERT INTO jobs (title, company_name, location, remote, url, source, first_seen, last_seen) 
                                            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                                            ON CONFLICT(url) DO UPDATE SET
                                            last_seen = ?""", (title, company_name, location, remote, url, source, time, time, time)
                                )
                    if cur.lastrowid == 0:
                        cnt_not_saved_jobs += 1
                    else:
                        cnt_saved_jobs += 1
                return [cnt_not_saved_jobs, cnt_saved_jobs] 
            

