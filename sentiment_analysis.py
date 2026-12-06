"""Reproducible, offline, headline-level economic sentiment analysis (Python 3)."""
from pathlib import Path
import argparse, csv, re, unicodedata
from collections import Counter, defaultdict
from datetime import date
from urllib.parse import urlsplit, urlunsplit

START, END = '2025-12-06', '2026-12-06'
POS = r'\b(?:growth|grow|grows|grew|growing|boost|boosts|boosting|strong|strongly|strengthen|strengthens|strengthening|robust|resilien\w*|rebound\w*|recover\w*|surge\w*|soar\w*|jump\w*|rise|rises|rose|rising|expand\w*|expansion|accelerat\w*|improv\w*|stable|stability|steady|momentum|opportunit\w*|boom\w*|gain\w*|up|lifts|beat|beats|tops|outpace\w*|record-breaking|turbocharge|vitality|solid|confiden\w*|positive|picks up|pick up|lead|leads|secures|secured|protection|cooperation|diversification)\b'
NEG = r'\b(?:weak\w*|slump\w*|slow\w*|fall\w*|fell|declin\w*|drop\w*|contract\w*|shrinks?|shrink\w*|falters?|stalls?|pressure|pressures|headwinds?|risk\w*|uncertain\w*|shock\w*|volatility|sluggish|curbs?|restrict\w*|tariffs?|tensions?|dispute\w*|war|jolt|undershoot\w*|miss\w*|imbalance\w*|struggl\w*|subdued|cut|cuts|reverse|loses momentum|downturn|balk|looms)\b'
# Phrases where the positive noun is governed by a negative direction (or vice versa).
OVERRIDES = [(r'\b(?:growth|momentum)\s+(?:slows?|slowed|weakens?|falls?|falters?)\b', -1),
             (r'\b(?:snaps?|ends?)\s+(?:record\s+)?(?:slump|contraction)\b', 1),
             (r'\b(?:ease|eases|easing)\s+(?:trade\s+)?tensions\b', 1),
             (r'\b(?:cut|cuts)\s+(?:chinese\s+)?(?:hybrid\s+vehicle\s+)?exports\b', -1),
             (r'\b(?:growth|demand)\s+(?:picks up|improves)\b', 1),
             (r'\b(?:trade|export)\s+surplus\b', 0),
             (r'\b(?:record|records)\s+(?:\$[\d.]+\s+trillion\s+)?trade surplus\b', 0)]

def normalize(s):
    return unicodedata.normalize('NFKC', s).replace('’', "'").casefold().strip()

def classify(title):
    t = normalize(title)
    p, n = [], []
    for pattern, sign in OVERRIDES:
        for match in re.finditer(pattern,t):
            if sign > 0: p.append(match.group())
            elif sign < 0: n.append(match.group())
        t = re.sub(pattern,' ',t)
    p += re.findall(POS,t)
    n += re.findall(NEG,t)
    # Mixed framing is retained separately; all mixed headlines map to Neutral.
    score = (len(p)-len(n))/max(1,len(p)+len(n))
    mixed = bool(p and n)
    label = 'Neutral' if mixed or not (p or n) else ('Positive' if p else 'Negative')
    return label, round(score,4), int(mixed), '; '.join(p), '; '.join(n)

def topic(title):
    t = normalize(title)
    if re.search(r'\b(?:freight|rail|railway|logistics|transit|transport)\b',t): return 'Logistics'
    if re.search(r'\b(?:tariff\w*|curbs?|trade row|trade war|hybrid vehicle|hybrid car|eu deal)\b',t): return 'Trade policy'
    if re.search(r'\b(?:trade|exports?|imports?|surplus)\b',t): return 'Trade flows'
    if re.search(r'\b(?:consum\w*|retail|spending|touris\w*|travel)\b',t): return 'Consumption'
    if re.search(r'\b(?:manufactur\w*|factory|pmi|industrial)\b',t): return 'Manufacturing'
    if re.search(r'\b(?:investment|investments|loans|forex|capital|price)\w*\b',t): return 'Investment and finance'
    return 'Macroeconomy'

def media_group(s):
    return s.split(' (')[0]

def scope(title):
    t=normalize(title)
    return 'China–Kazakhstan / Central Asia' if re.search(r'kazakh|astana|central asia',t) else 'China economy / global trade'

def canonical_url(s):
    u=urlsplit(s); return urlunsplit((u.scheme,u.netloc,u.path.rstrip('/'),u.query if 'fidelity.com' in u.netloc else '', ''))

def write_csv(path,rows,fields):
    with open(path,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

def main(input_path,output_dir):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    with open(input_path,encoding='utf-8-sig',newline='') as f: raw=list(csv.DictReader(f))
    seen_titles,seen_urls=set(),set(); cleaned=[]
    for r in raw:
        d=date.fromisoformat(r['date']).isoformat(); title=r['headline'].strip(); url=r['url'].strip(); source=r['media'].strip()
        if not (START<=d<=END and title and source and url.startswith('https://')): continue
        key=re.sub(r'[^\w]+',' ',normalize(title)); link=canonical_url(url)
        if key in seen_titles or link in seen_urls: continue
        seen_titles.add(key); seen_urls.add(link); cleaned.append(dict(date=d,headline=title,media=source,url=url))
    cleaned.sort(key=lambda r:(r['date'],r['media'],r['headline']))
    results=[]
    for i,r in enumerate(cleaned,1):
        label,score,mixed,p,n=classify(r['headline'])
        results.append(dict(news_id=f'N{i:03d}',**r,month=r['date'][:7],media_group=media_group(r['media']),scope=scope(r['headline']),topic=topic(r['headline']),sentiment=label,sentiment_score=score,mixed_flag=mixed,positive_terms=p,negative_terms=n))
    assert len(results)>=100, f'Only {len(results)} distinct items; at least 100 required.'
    assert classify('China factory growth slows')[0]=='Negative'
    assert classify('China factory activity snaps record slump')[0]=='Positive'
    assert classify('China trade surplus')[0]=='Neutral'
    assert classify('Exports surge while domestic demand remains weak')[0]=='Neutral'
    write_csv(output_dir/'news_headlines.csv',cleaned,['date','headline','media','url'])
    write_csv(output_dir/'news_sentiment.csv',results,list(results[0]))
    counts=Counter(r['sentiment'] for r in results)
    summary=[dict(sentiment=k,count=counts[k],share=round(counts[k]/len(results),6)) for k in ['Positive','Neutral','Negative']]
    write_csv(output_dir/'sentiment_summary.csv',summary,['sentiment','count','share'])
    monthly=defaultdict(Counter)
    for r in results: monthly[r['month']][r['sentiment']]+=1
    rows=[dict(month=m,sentiment=k,count=c[k],total=sum(c.values()),share=round(c[k]/sum(c.values()),6)) for m,c in sorted(monthly.items()) for k in ['Positive','Neutral','Negative']]
    write_csv(output_dir/'sentiment_monthly.csv',rows,['month','sentiment','count','total','share'])
    for field,filename in [('media_group','sentiment_by_media.csv'),('scope','sentiment_by_scope.csv')]:
        group=defaultdict(Counter)
        for r in results: group[r[field]][r['sentiment']]+=1
        rows=[{field:m,'sentiment':k,'count':c[k],'total':sum(c.values()),'share':round(c[k]/sum(c.values()),6)} for m,c in sorted(group.items()) for k in ['Positive','Neutral','Negative']]
        write_csv(output_dir/filename,rows,[field,'sentiment','count','total','share'])
    print(f'{len(raw)} input, {len(results)} unique valid headlines, {len(raw)-len(results)} removed; {sum(r["mixed_flag"] for r in results)} mixed headlines.')
    print(summary); print('Scope:',Counter(r['scope'] for r in results)); print('Media:',Counter(r['media_group'] for r in results))
    return results

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--input',default='news_headlines.csv'); parser.add_argument('--output',default='results'); args=parser.parse_args(); main(args.input,args.output)
