from storage import init_db, save_jobs
from pathlib import Path
from collect_jobs import get_data_from_url, design_for_arbeitnow, design_for_ashbyhq, final_datasets

def main():
    urls = ['https://www.arbeitnow.com/api/job-board-api', 'https://api.ashbyhq.com/posting-api/job-board/sentry']
    init_db()

    arbeit_response = get_data_from_url(urls[0])
    ashby_response = get_data_from_url(urls[1])

    if arbeit_response is None or ashby_response is None:
        print("One of sites return 0")
    else:
        arbeit_jobs = design_for_arbeitnow(arbeit_response)
        ashby_jobs = design_for_ashbyhq(ashby_response)

        if not arbeit_jobs or not ashby_jobs:
            print("One of sites return 0. Last file was saved")
        else:
            all_jobs = final_datasets(arbeit_jobs, ashby_jobs)
            save_jobs(all_jobs)
            print(f"Arbeitnow: {len(arbeit_jobs)}, Ashby: {len(ashby_jobs)}")
            print(f"After deleted copies: {len(all_jobs)}")

if __name__ == "__main__":
    main()