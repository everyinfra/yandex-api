"""Yandex API 示例（Yandex API in Python）。

  python main.py places coffee --out places.csv         # 找商户 / find businesses
  python main.py reviews "<商户链接>" --out reviews.csv # 商户评价 / reviews
  python main.py market "iphone 15" --out market.csv    # 搜商品 / search products
"""
import argparse

from everyinfra import fetch, report

SORTS = ["newest", "relevance", "top_rated", "lowest_rated"]
CITYS = ["chelyabinsk", "kazan", "krasnodar", "krasnoyarsk", "moscow", "nizhny_novgorod", "novosibirsk", "omsk", "perm", "rostov_on_don", "saint_petersburg", "samara", "ufa", "volgograd", "voronezh", "yekaterinburg"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pl = sub.add_parser("places", help="按关键词找地图商户 / find businesses")
    pl.add_argument("keyword")
    pl.add_argument("--location", help="城市，默认 Moscow / city, Moscow by default")
    r = sub.add_parser("reviews", help="商户评价 / reviews of a business")
    r.add_argument("url")
    r.add_argument("--sort", choices=SORTS, help="newest / relevance / top_rated / lowest_rated")
    m = sub.add_parser("market", help="按关键词搜 Market 商品 / search Market products")
    m.add_argument("keyword")
    m.add_argument("--city", choices=CITYS, help="城市 / city")
    for x in (pl, r, m):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "places":
        params = {"keyword": a.keyword, **({"location": a.location} if a.location else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "reviews":
        params = {"url": a.url, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("reviews", params)
    else:
        params = {"keyword": a.keyword, **({"city": a.city} if a.city else {})}
        rows, charged = fetch("market", params)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
