"""用 Crossref 检索公开书目元数据，并输出带检索参数的 JSON。"""

import argparse
import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://api.crossref.org/works"
USER_AGENT = "CyberVisor (Crossref metadata search)"


def search(query, limit, from_year, to_year):
    params = {
        "query.bibliographic": query,
        "rows": limit,
        "select": "DOI,title,author,published,container-title,type,URL",
    }
    filters = []
    if from_year is not None:
        filters.append(f"from-pub-date:{from_year:04d}-01-01")
    if to_year is not None:
        filters.append(f"until-pub-date:{to_year:04d}-12-31")
    if filters:
        params["filter"] = ",".join(filters)

    url = f"{ENDPOINT}?{urlencode(params)}"
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=20) as response:
        message = json.load(response)["message"]

    return {
        "source": "Crossref",
        "query": query,
        "filters": filters,
        "limit": limit,
        "total_results": message["total-results"],
        "records": [record(item) for item in message["items"]],
    }


def record(item):
    date_parts = item.get("published", {}).get("date-parts") or [[]]
    return {
        "doi": item.get("DOI"),
        "title": next(iter(item.get("title", [])), None),
        "authors": [
            author.get("name") or " ".join(
                author[key] for key in ("given", "family") if author.get(key)
            )
            for author in item.get("author", [])
        ],
        "year": next(iter(date_parts[0]), None),
        "venue": next(iter(item.get("container-title", [])), None),
        "type": item.get("type"),
        "url": item.get("URL"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="书目关键词或文献题名")
    parser.add_argument("--limit", type=int, default=12, help="最多返回的条数，1 至 100")
    parser.add_argument("--from-year", type=int, help="起始发表年份")
    parser.add_argument("--to-year", type=int, help="结束发表年份")
    args = parser.parse_args()
    query = args.query.strip()
    if not query:
        parser.error("请输入检索词。")
    if not 1 <= args.limit <= 100:
        parser.error("--limit 必须在 1 至 100 之间。")
    years = (args.from_year, args.to_year)
    if any(year is not None and not 1 <= year <= 9999 for year in years):
        parser.error("请输入有效的四位年份。")
    if all(year is not None for year in years) and args.from_year > args.to_year:
        parser.error("起始年份不能晚于结束年份。")

    try:
        result = search(query, args.limit, *years)
    except HTTPError as error:
        parser.exit(1, f"Crossref 请求失败（HTTP {error.code}）。\n")
    except (URLError, TimeoutError) as error:
        parser.exit(1, f"Crossref 连接失败（{error}）。\n")
    except (KeyError, ValueError, TypeError, AttributeError, IndexError):
        parser.exit(1, "Crossref 返回了无法解析的元数据。\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
