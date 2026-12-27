# job-collector

A small Python CLI that collects public job postings from [Arbeitnow](https://www.arbeitnow.com/api/job-board-api) and [Sentry's Ashby job board](https://jobs.ashbyhq.com/sentry). It normalizes the responses, removes duplicate URLs, and stores the jobs in a local SQLite database. This is a learning project and a work in progress.

## Requirements

- Python 3.10 or newer
- Internet connection

The project uses only Python's standard library. No packages or API keys are needed.

## Run

From this directory:

```bash
python main.py
```

The command creates `jobs.db` in the project directory if it does not exist. On a successful run, it prints the number of jobs returned by each source and the total after URL deduplication. Repeated runs update `last_seen` for existing URLs and add new URLs; `first_seen` is retained. If either source fails or returns no jobs, the run does not save the fetched jobs.

The database contains a `jobs` table with these columns:

| Column | Meaning |
| --- | --- |
| `id` | Local row ID |
| `title` | Job title |
| `company_name` | Employer |
| `location` | Location supplied by the source |
| `remote` | Remote flag stored as text (`True` or `False`) |
| `url` | Unique link to the posting |
| `source` | `arbeitnow` or `ashbyhq` |
| `first_seen` | Time first inserted into the database |
| `last_seen` | Time last encountered by the collector |

Times are stored in the computer's local time, to the nearest second.

## Project structure

```text
main.py          Entry point and collection workflow
collect_jobs.py  API requests, normalization, and URL deduplication
storage.py       SQLite table creation and saving jobs
helper.py        Timestamp helper
README.md        Project documentation
LICENSE          License
```

## Data limits

Sentry's Ashby board is one company's career page, not a second job aggregator. A `remote` value does not mean that a job is available from every country. The script does not check visa sponsorship, work authorization, or whether a role suits a particular applicant. Always verify those details on the employer's current job page.

## Next steps

- Add a command to search and filter saved jobs.
- Add more public job boards.
