# job-collector
A small Python CLI that collects public job postings from [Arbeitnow](https://www.arbeitnow.com/api/job-board-api) and [Sentry's Ashby job board](https://jobs.ashbyhq.com/sentry). It converts both API responses to the same format, removes duplicate URLs, and writes the result to `jobs.all.json`.

This is a learning project and a work in progress.

## Requirements

- Python 3.10 or newer
- Internet connection

The script uses only Python's standard library. No packages or API keys are needed.

## Run

From this directory:

```bash
python collect_jobs.py
```

The script prints the number of jobs from each source and the number left after deduplication. It writes `jobs.all.json` next to the script. If either source fails or returns no jobs, the existing output file is left unchanged.

Each saved job has these fields:

```json
{
  "title": "Example title",
  "company_name": "Example company",
  "location": "Example city",
  "remote": false,
  "url": "https://example.com/job",
  "source": "arbeitnow"
}
```

## Data limits

Sentry's Ashby board is one company's career page, not a second job aggregator. A `remote` value does not mean that a job is available from every country. The script does not check visa sponsorship, work authorization, or whether a role suits a particular applicant. Always verify those details on the employer's current job page.

## Next steps

- Store postings in a database and track changes between runs.
- Add more public job boards.
- Provide search and filtering through an API.
