"""Validate this college-town evidence packet without a network connection."""
from argparse import ArgumentParser
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path

D = Path(__file__).resolve().parent
ROOT = D.parents[1]

def table(name):
    with (D / name).open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def verify():
    for line in (D / 'SHA256SUMS').read_text().splitlines():
        expected, name = line.split('  ', 1)
        require(digest(D / name) == expected, 'Changed evidence file: ' + name)
    facts = table('facts.tsv')
    sources = {s['id']: s for s in table('sources.tsv')}
    with (ROOT / 'observations.csv').open(newline='') as stream:
        index = {r['id']: r for r in csv.DictReader(stream)}
    require(len(facts) == len({r['id'] for r in facts}), 'Duplicate observation IDs')
    for r in facts:
        root_row = index[r['id']]
        require(sources[r['source_id']]['url'] == root_row['source_url'], 'Source mismatch: '+r['id'])
        require((r['value'] == '') == (r['unit'] == ''), 'Missing unit/value: '+r['id'])
        require(root_row['status']==r['status'], 'Status mismatch: '+r['id'])
        if r['unit'] != 'USD' or r['operator'] != '=':
            require(not root_row['price_usd'], 'Non-price in price column: '+r['id'])
    for p in json.loads((D/'photo-credits.json').read_bytes()):
        require(digest(D/p['file']) == p['file_sha256'], p['file'])

    def price(source, prefix):
        matches=[r for r in facts if r['source_id']==source and r['label'].startswith(prefix)]
        require(len(matches)==1, 'Ambiguous fact '+source+' '+prefix)
        return Decimal(matches[0]['value'])

    for source, house, share, people in [
        ('gh-manager','612 Prairie St, three-bedroom','612 Prairie St, equal',3),
        ('gh-fifth','1425 5th Ave, three-bedroom','1425 5th Ave, equal',3),
        ('th-honey','1813 Honeysuckle Drive, 3BR','1813 Honeysuckle Drive, three-person',3),
        ('th-bamboo','215 Bamboo Drive, 5BR','215 Bamboo Drive, five-person',5),
        ('th-dent','852 Dent Street, 4BR','852 Dent Street, four-person',4)]:
        require(round(price(source,house)/people,2)==price(source,share), 'Rent share mismatch: '+house)
    require(price('gh-fees','Basic campus')+price('gh-plans','Unlimited dining')==17784,'Grinnell annual total')
    require(price('gh-fifth','1425 5th Ave, equal')*12+price('gh-plans','Minimum required')==8710,'Grinnell rental scenario')
    items=('large white eggs','chicken ramen','classic franks','hass avocado')
    for source in ('gf-walmart','tf-walmart'):
        values=[]
        for item in items:
            rows=[r for r in facts if r['source_id']==source and item in r['label'].lower()]
            require(len(rows)==1, source+' '+item)
            values.append(Decimal(rows[0]['value']))
        require(sum(values)==Decimal('8.18'),source+' basket mismatch')
    for place in ('grinnell','tallahassee'):
        shares=[r for r in facts if r['kind']=='residency_share' and r['place']==place]
        for basis in set(r['basis'] for r in shares):
            require(sum(Decimal(r['value']) for r in shares if r['basis']==basis)==100,place+' CDS denominator')
        pell=next(r for r in table('ipeds-figure-12.tsv') if r['place']==place and r['category']=='Federal Pell grants')
        require(any(r['place']==place and r['label']=='Pell grant recipients' and r['value']==pell['percent'] for r in facts), 'Pell data mismatch')
        name='Grinnell College' if place=='grinnell' else 'Florida State University'
        income=next(r for r in table('parent-income.tsv') if r['name']==name)['par_median']
        require(any(r['place']==place and r['label']=='Median parental household income' and r['value']==income for r in facts), 'Income data mismatch')
    require({r['source_id'] for r in table('http-receipts.tsv')}==set(sources),'Missing HTTP receipt')
    print(f"Verified {len(facts)} observations, {len(sources)} sources, and both place profiles.")

def check_body(source_id, path):
    receipts=table('http-receipts.tsv')+table('extraction-inputs.tsv')
    matches=[r for r in receipts if r['source_id']==source_id]
    require(matches, 'Unknown source '+source_id)
    observed=digest(path)
    print('SHA-256',observed)
    require(any(observed==r['sha256'] for r in matches),'Different bytes; review the saved locator before updating any claim.')
    print('Matches a recorded response. Consult status and locator to interpret it.')

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--body',nargs=2,metavar=('SOURCE_ID','DOWNLOADED_FILE'))
    args=parser.parse_args()
    if args.body:
        check_body(args.body[0],Path(args.body[1]))
    else:
        verify()
