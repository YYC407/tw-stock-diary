import json, datetime, pathlib, urllib.request, time, re

sources = [
    ('https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL','Code','ClosingPrice','Name'),
    ('https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes','SecuritiesCompanyCode','Close','CompanyName')
]
path = pathlib.Path(__file__).parent / 'site' / 'market.json'

def parse(rows, code, close, name):
    result = {}
    for row in rows:
        symbol = row[code].strip()
        if not re.fullmatch('[0-9]{4}[A-Z0-9]{0,2}',symbol):
            continue
        raw = row['Date'].replace('/','')
        if len(raw)==7:
            raw = str(int(raw[:3])+1911)+raw[3:]
        date = datetime.datetime.strptime(raw,'%Y%m%d').date().isoformat()
        try:
            price = float(row[close].replace(',',''))
        except (AttributeError, ValueError):
            continue
        if 0 < price < 1e8:
            try:
                change = float(row['Change'])
            except (TypeError,ValueError):
                change = None
            result[symbol] = (row[name],date,price,change)
    if len(result)<300:
        raise ValueError('Incomplete market response')
    return result

def fetch(url,*fields):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=45) as response:
                return parse(json.loads(response.read()),*fields)
        except Exception:
            if attempt==2:
                raise
            time.sleep(10)

def update():
    data = json.loads(path.read_text()) if path.exists() else {}
    failed = []
    for source in sources:
        try:
            quotes = fetch(*source)
        except Exception as error:
            failed.append(str(error))
            continue
        for code,(name,date,price,change) in quotes.items():
            stock = data.setdefault(code,dict(prices={}))
            stock.setdefault('changes',{})[date] = change
            stock['name'] = name
            stock['prices'][date] = price
    if data:
        path.write_text(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':')))
    if failed:
        raise RuntimeError(failed)

if __name__=='__main__':
    update()
