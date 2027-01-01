"""Syncs the homepage: TIER top-5 strip, lists tile counts/date, and the deck tiles' order (index order)."""
import json,re,os
from decks import DN,ROOT


def sync(IX,A):
    F=os.path.join(ROOT,'index.html'); s=open(F,encoding='utf-8').read()
    rows=IX['rows']
    top=[[DN[r['deck']][0],r['idx'],DN[r['deck']][1]] for r in [r for r in rows if r['nl']][:5]]
    s=re.sub(r'const TIER = \[.*?\];','const TIER = '+json.dumps(top,ensure_ascii=False,separators=(',',':')).replace('],[','],[')+';',s)
    nl=len(A); nd=len({r['d'] for r in A})
    a=s.index('{sec:"meta", date:'); b=s.index('links:',a)
    blk=s[a:b]
    blk=re.sub(r'date:"[\d-]+"','date:"'+IX['last']+'"',blk,count=1)  # tile date = data date, so the hero's 最近更新 follows the data
    blk=re.sub(r'code:"\d+ LISTS · \d+ LEADERS"',f'code:"{nl} LISTS · {nd} LEADERS"',blk)
    blk=re.sub(r'd:"\d+ 个领航卡、\d+ 份上位牌表[。，][^"]*"',f'd:"{nd} 个领航卡、{nl} 份上位牌表，每天自动更新。每个卡组给最佳 50 张加 10 张候补，指数分成绩、上限、出场、近况。"',blk)
    blk=re.sub(r'd:"\d+ leaders, \d+ top lists[.,][^"]*"',f'd:"{nd} leaders, {nl} top lists, updated daily. Best 50 plus 10 alternates per deck; the index splits results, ceiling, play rate and recent form."',blk)
    s=s[:a]+blk+s[b:]
    # deck tiles: index order; folded (not recommended) tiles stay where they are
    i=s.index('  {sec:"decks", date:'); j=s.index('  {sec:"decks", fold:true'); blk=s[i:j]
    tiles=re.split(r'(?m)^(?=  \{sec:"decks", date:)',blk)[1:]
    rank={DN[r['deck']][1]:n for n,r in enumerate(rows)}
    tiles.sort(key=lambda t: rank.get(re.search(r'code:"[^"]*· ([A-Z]+\d*-\d{3})"',t).group(1),999))
    s=s[:i]+''.join(tiles)+s[j:]
    open(F,'w',encoding='utf-8').write(s)
    return top
