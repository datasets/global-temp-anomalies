"""Rebuild the frozen snapshot from NASA GISTEMP v4, using complete years only."""
import csv
import io
import json
import pathlib
import subprocess
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = 'https://data.giss.nasa.gov/gistemp/tabledata_v4/'
HEADER = ['Year', 'Land', 'Land and Ocean', 'N Hem', 'S Hem', 'Band 1', 'Band 2', 'Band 3']

def fetch(name, skip=0):
    text = subprocess.check_output(['curl', '--fail', '--location', '--retry', '3', '--max-time', '60', BASE+name], text=True)
    rows = list(csv.DictReader(io.StringIO('\n'.join(text.splitlines()[skip:]))))
    if not rows or 'Year' not in rows[0]:
        raise ValueError('NASA response is not a year-indexed CSV')
    (ROOT/'archive').mkdir(exist_ok=True)
    (ROOT/'archive'/name).write_text(text)
    return rows

def main():
    land = {r['Year']: r['J-D'] for r in fetch('GLB.Ts.csv', 1) if r['J-D'] != '***'}
    zones = fetch('ZonAnn.Ts+dSST.csv')
    annual = []
    for r in zones:
        if r['Year'] not in land:
            continue
        values = [land[r['Year']]] + [r[k] for k in ['Glob','NHem','SHem','24N-90N','24S-24N','90S-24S']]
        annual.append([r['Year']] + [str(Decimal(v).quantize(Decimal('.01'))) for v in values])
    years = [int(r[0]) for r in annual]
    if years != list(range(1880, years[-1]+1)) or years[-1] < 2025:
        raise ValueError('Incomplete NASA annual history')
    smooth = []
    for i, row in enumerate(annual):
        values = ['']*7
        if 2 <= i < len(annual)-2:
            values = [str((sum(Decimal(r[j]) for r in annual[i-2:i+3])/5).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)) for j in range(1,8)]
        smooth.append([row[0]]+values)
    for name, rows in [('global-temp-annual.csv',annual),('global-temp-5yr.csv',smooth)]:
        with (ROOT/'data'/name).open('w', newline='') as f:
            w=csv.writer(f,lineterminator='\n');w.writerow(HEADER);w.writerows(rows)
    mirror = [{k: (v if k == 'Year' else float(v)) for k,v in zip(HEADER,row)} for row in annual]
    (ROOT/'data/global-temp-annual.json').write_text(json.dumps(mirror, indent=2)+'\n')
    print(f'Wrote {len(annual)} annual and {len(smooth)} five-year rows through {years[-1]}')

if __name__ == '__main__': main()
