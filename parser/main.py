import re
import requests
from bs4 import BeautifulSoup as BS

PRZK_URL = 'https://przk.kg/api/news'
PRZK_HEADERS = {
    'Accept': 'application/json, text/plain, */*',
    'User-Agent': ''
}


def get_json(url, params=None):
    return requests.get(url, headers=PRZK_HEADERS, params=params, timeout=15)


def get_data_przk(data):
    list = []
    for item in data:
        list.append({
            'id' : item.get('id'),
            'title': item.get('title'),
        })
    return list


def parsing_przk():
    response = get_json(PRZK_URL, params={'lang': 'ru'})
    if response.status_code == 200:
        return get_data_przk(response.json())
    else:
        raise Exception(f'Ошибка парсинга! Код: {response.status_code}')


# if __name__ == '__main__':
#     result = parsing_przk()
#     print(json.dumps(result, ensure_ascii=False, indent=2))

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////

ENTER_URL = 'https://enter.kg/monitory_bishkek'
ENTER_HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'User-Agent': ''
}


def get_html(url, params=None):
    return requests.get(url, headers=ENTER_HEADERS, params=params, timeout=15)


def get_data_enter(html):
    bs = BS(html, features='html.parser')

    links = []
    for a in bs.find_all('a', href=True):
        if a['href'].endswith('-detail') and a.get_text(strip=True):
            links.append(a)

    prices = re.findall(r'Цена:([\d\s]+?)Сом', bs.get_text(' '))

    result = []
    for a, price in zip(links, prices):
        result.append({
            'title': a.get_text(strip=True),
            'price': int(price.replace(' ', '')),
            # 'url': 'https://enter.kg' + a['href'],
        })
    return result


def parsing_enter():
    response = get_html(ENTER_URL)
    if response.status_code == 200:
        return get_data_enter(response.text)
    else:
        raise Exception(f'Ошибка парсинга! Код: {response.status_code}')


if __name__ == '__main__':
    import json
    import sys

    # Чтобы русский текст корректно печатался в Windows-консоли.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    print("PRZK — последние новости:")
    print(json.dumps(parsing_przk()[:3], ensure_ascii=False, indent=2))

    print("\nenter.kg — первые товары раздела «Мониторы»:")
    print(json.dumps(parsing_enter()[:3], ensure_ascii=False, indent=2))
