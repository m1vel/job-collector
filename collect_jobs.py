import json
import urllib.request, urllib.error
from pathlib import Path

def get_data_from_url(url: str) -> dict | None:
    #This function is intended to retrieving vacancies data, sort them, then return list with vacancies
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'career-study/0.1'})
        with urllib.request.urlopen(request, timeout=15) as url_data:
            data = (json.load(url_data))
        return data
    except urllib.error.HTTPError as e:
        print(f'HTTP Error: {e.code} - {e.reason}')
    except urllib.error.URLError as e:
        print(f'URL Error: {e.reason}')


def design_for_arbeitnow(data: dict) -> list:
    data_set = []
    for i in data["data"]:
        data_set.append(
            {
                "title": i["title"],
                "company_name": i["company_name"],
                "location": i["location"],
                "remote": i["remote"],
                "url": i["url"],
                "source": "arbeitnow"
            })
    return data_set

def design_for_ashbyhq(data: dict) -> list:
    data_set = []
    for i in data["jobs"]:
        if i["isListed"]:
            data_set.append(
                        {
                            "title": i["title"],
                            "company_name": "Sentry",
                            "location": i["location"],
                            "remote": i["isRemote"],
                            "url": i["jobUrl"],
                            "source": "ashbyhq"
                        })
    return data_set

def save_to_file(data: list, path_to_file: str):
    #this function save data in json-file
    with open(path_to_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def final_datasets(arbeit: list, ashbyhq: list) -> list:
    #This function set a lists by urls and sort
    urls = set()
    remaining_vacancies = []
    for i in arbeit:
        if i["url"] not in urls:
            urls.add(i["url"])
            remaining_vacancies.append(i)
    for i in ashbyhq:
            if i["url"] not in urls:
                urls.add(i["url"])
                remaining_vacancies.append(i)
    return remaining_vacancies

urls = ['https://www.arbeitnow.com/api/job-board-api', 'https://api.ashbyhq.com/posting-api/job-board/sentry']
path_to_file = Path(__file__).resolve().parent / "jobs.all.json"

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
        save_to_file(all_jobs, path_to_file)
        print(f"Arbeitnow: {len(arbeit_jobs)}, Ashby: {len(ashby_jobs)}")
        print(f"After deleted copies: {len(all_jobs)}")