import json
import urllib.request, urllib.error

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