"""Builds lists/op18/index.html from lists-base.tpl (hand-made page frame) + the data stores. Run through update.py."""
import json,re,os,html as H
from collections import defaultdict
from decks import ROOT,DN,AN,COL
HERE=os.path.dirname(os.path.abspath(__file__))
PAGE=os.path.join(ROOT,'lists/op18/index.html')
s=open(os.path.join(HERE,'lists-base.tpl'),encoding='utf-8').read()
rows=IX['rows']; idx={r['deck']:r for r in rows}     # IX, A are passed in by update.py
HAVE={f[:-4] for f in os.listdir(os.path.join(ROOT,'lists/op18/cards'))}
def dkey(r): return int(r['iso'].replace('-',''))
def T(zh,en,ja,tag='span'): return f'<{tag} class="t" lang="zh">{zh}</{tag}><{tag} class="t" lang="en">{en}</{tag}><{tag} class="t" lang="ja">{ja}</{tag}>'
def src(c): return f'https://wsrv.nl/?url=asia-en.onepiece-cardgame.com/images/cardlist/card/{c}.png&amp;w=360&amp;output=jpg' if c not in HAVE else f'cards/{c}.jpg'
CV={'R':'var(--cR)','G':'var(--cG)','B':'var(--cB)','P':'var(--cP)','Y':'var(--cY)','K':'var(--cK)'}
def cvars(d): c=COL[d]; return f'--c1:{CV[c[0]]};--c2:{CV[c[-1]]}'
def dots(d): return '<span class="dots" aria-hidden="true">'+''.join(f'<i style="background:{CV[ch]}"></i>' for ch in COL[d])+'</span>'
def thumb(d,cls='thumb'): return f'<span class="{cls}"><img src="{src(DN[d][1])}" alt="" width="180" height="251" decoding="async"></span>'
CTY={'JP':('日本','Japan','日本'),'HK':('香港','Hong Kong','香港'),'Malaysia':('马来西亚','Malaysia','マレーシア'),'China':('中国','China','中国'),'PH':('菲律宾','Philippines','フィリピン'),'SG':('新加坡','Singapore','シンガポール'),'Overseas':('海外','Overseas','海外'),'TH':('泰国','Thailand','タイ'),'TW':('台湾','Taiwan','台湾'),'KR':('韩国','Korea','韓国'),'ID':('印尼','Indonesia','インドネシア'),'VN':('越南','Vietnam','ベトナム')}
by=defaultdict(list)
for r in A: by[r['d']].append(r)
# ---------- meters
def bar(v):
    if v is None: return '<span class="mb"><i style="width:0"></i></span><span class="mv dim">–</span>'
    lvl='hi' if v>=70 else 'mid' if v>=40 else 'lo'
    return f'<span class="mb {lvl}"><i style="width:{v}%"></i></span><span class="mv {lvl}">{v}</span>'
def dims(r):
    cap=r['s_cap'] if r['pg'] else None
    tough=None if not r['og'] or r['og']<4 else min(100,round(r['orel']/2))
    return [('res',T('成绩','Results','成績'),r['s_res']),('cap',T('上限','Ceiling','上限'),cap),('pr',T('出场','Play rate','使用率'),r['s_pr']),('rec',T('近况','Recent','直近'),r['s_rec'])]
def meters(r): return '<div class="ms">'+''.join(f'<div class="m"><span class="ml">{lab}</span>{bar(v)}</div>' for k,lab,v in dims(r))+'</div>'
def badge(d):
    r=idx[d]; return f'<div class="dbadge"><div class="tot"><b>{r["idx"]}</b><span>{T("自家指数","House index","独自指数")}</span></div>{meters(r)}</div>'
# ---------- lists
def grid(cards,lead=True):
    out=[]
    for i,(cid,n) in enumerate(cards):
        q=T("领航卡","Leader","リーダー") if i==0 else f'×{n}'
        out.append(f'<figure class="card{" lead" if i==0 else ""}"><img src="{src(cid)}" alt="{cid}" width="180" height="251" loading="lazy" decoding="async"><span class="qty">{q}</span><figcaption>{cid}</figcaption></figure>')
    return '<div class="grid">'+''.join(out)+'</div>'
def textbox(cards): return f'<details><summary>{T("文字牌表（可贴进模拟器）","Text list (paste into a simulator)","テキストレシピ（シミュレーター用）")}</summary><button type="button" class="copy">{T("复制","Copy","コピー")}</button><code>'+'\n'.join(f'{n}x{c}' for c,n in cards)+'</code></details>'
TN={'FlameFlame':'Coliseum','Championship 1on1':'Championship 1on1','FB EX':'Flagship Battle EX','1v1':'BCF 1on1 Regionals','CS Kuala Lumpur':'CS Kuala Lumpur 1on1'}
def listmeta(r):
    chips=''
    if r.get('pre'): chips+=f'<span class="chip pre">{T("禁限前","Pre-ban","禁止制限前")}</span>'
    if r.get('dup'): chips+=f'<span class="chip dup">{T(f"已合并重复的 {r['dup']}",f"Merged duplicate {r['dup']}",f"{r['dup']}の重複を統合")}</span>'
    return f'<span>{T(*CTY[r["cty"]])} · {r["date"]} · {H.escape(TN.get(r["tn"],r["tn"]))} · {H.escape(r["host"])}</span><span><b>{H.escape(r["au"])}</b> {H.escape(r["pl"])}</span>{chips}'
def cand(d,rep):
    others=[r for r in by[d] if r is not rep]
    base=dict(rep['cards']); ext=defaultdict(list)
    for r in others:
        for c,n in r['cards']:
            x=n-base.get(c,0)
            if x>0 and c!=rep['cards'][0][0]: ext[c].append(x)
    items=sorted(ext.items(),key=lambda kv:(-len(kv[1]),-sum(kv[1])/len(kv[1]),kv[0]))
    out=[];tot=0
    for c,xs in items:
        if tot>=10: break
        n=min(max(1,round(sum(xs)/len(xs))),10-tot,4); out.append((c,n,len(xs))); tot+=n
    no=len(others)
    if not out:
        return f'<div class="cands"><h3>{T("候补","Alternates","候補")}</h3><p class="note">{T("这个领航卡目前只有 1 份牌表，没有其他牌表可以比对出候补，有新牌表后再补。","Only one list for this leader so far, so there is nothing to compare for alternates yet.","このリーダーはまだレシピが1件のみで、候補を出す比較対象がない。")}</p></div>'
    figs=''.join(f'<figure class="card"><img src="{src(c)}" alt="{c}" width="180" height="251" loading="lazy" decoding="async"><span class="qty">+{n}</span><figcaption>{c} · {k}/{no}</figcaption></figure>' for c,n,k in out)
    txt='\n'.join(f'{n}x{c}' for c,n,k in out)
    note=T(f'从同领航卡另外 {no} 份牌表里挑：别人比这份多放的卡，按“多少份牌表这样放”排序，共 {tot} 张。卡号后的 x/{no} 是有几份牌表放了它。',f'Picked from the other {no} lists with this leader: cards they run beyond this list, ranked by how many lists do it; {tot} cards. x/{no} after the ID = how many lists run it.',f'同じリーダーの他{no}件から、このレシピより多く入れているカードを採用数順に{tot}枚。番号の後のx/{no}は採用レシピ数。')
    if tot<10: note+=T(f' 其他牌表的差异只有 {tot} 张，所以不满 10 张。',f' Only {tot} cards differ, so fewer than 10.',f' 差分が{tot}枚のみのため10枚未満。')
    return f'<div class="cands"><h3>{T(f"候补 {tot} 张",f"{tot} alternates",f"候補{tot}枚")}</h3><p class="note">{note}</p><div class="grid">{figs}</div><details><summary>{T("文字候补表","Text list","テキスト")}</summary><button type="button" class="copy">{T("复制","Copy","コピー")}</button><code>{txt}</code></details></div>'
def more(d,rep):
    others=sorted([r for r in by[d] if r is not rep],key=lambda r:(r.get('pre',False),-dkey(r)))
    if not others: return ''
    h=f'<details class="more"><summary>{T(f"其他牌表（{len(others)} 份，展开参考）",f"Other lists ({len(others)}, tap to open)",f"他のレシピ（{len(others)}件・タップで表示）")}</summary>'
    for r in others: h+=f'<div class="other"><div class="meta">{listmeta(r)}</div>{grid(r["cards"])}{textbox(r["cards"])}</div>'
    return h+'</details>'
exec(open(os.path.join(HERE,'notes.py'),encoding='utf-8').read())   # REP, NEWNOTE, SRC6, NEW sections notes
PW={'1st':0,'2nd':1,'T4':2,'T8':3}
TW={'FlameFlame':0,'Championship 1on1':1,'1v1':1}
def best(d):   # auto: best placing at the biggest event, newest first
    def k(r):
        big=0 if r['tn'] in TW or r['tn'].startswith('CS') else 1
        return (big, PW.get(r['pl'].split(' ')[0].split('(')[0],4), -dkey(r))
    return sorted(by[d],key=k)[0]
def pick(d):
    if d not in REP: return best(d)
    au,date=REP[d]
    return [r for r in by[d] if r['au']==au and (date is None or r['date']==date)][0]
# ---------- patch deck sections
secs={m.group(1):m.group(0) for m in re.finditer(r'<section id="(\w+)".*?</section>',s,re.S)}
def endmore(body,k):
    depth=0
    for t in re.finditer(r'<details|</details>',body[k:]):
        depth+= 1 if t.group()=='<details' else -1
        if depth==0: return k+t.end()
def patch(d,sec):
    a=sec.index('<div class="dbadge">'); b=sec.index('<div class="meta">',a)
    chunk=sec[a:b]; tail=chunk[len(chunk.rstrip()):]
    assert chunk.rstrip().endswith('</div></div></div></div>'),d
    sec=sec[:a]+badge(d)+'</div>'+tail+sec[b:]
    if not by[d] or d in ('Big Mom',): return sec
    n=len(by[d])
    sec=re.sub(r'共 \d+ 份牌表</span><span class="t" lang="en">\d+ lists</span><span class="t" lang="ja">レシピ \d+ 件',f'共 {n} 份牌表</span><span class="t" lang="en">{n} lists</span><span class="t" lang="ja">レシピ {n} 件',sec)
    rep=pick(d)
    if d in NEWNOTE:   # main list changed: rewrite meta line, note, grid and text list
        m0=sec.index('<div class="meta">'); m1=sec.index('<h3 class="best">')
        meta=f'<div class="meta">{listmeta(rep)}<span>{T("来源","Source","出典")}：{SRC6[rep.get("src","optd")]}</span><span>{T(f"共 {n} 份牌表",f"{n} lists",f"レシピ {n} 件")}</span></div><p class="note">{T(*NEWNOTE[d])}</p>'
        sec=sec[:m0]+meta+sec[m1:]
        g0=sec.index('<div class="grid">',sec.index('<h3 class="best">')); g1=sec.index('<div class="cands">',g0)
        sec=sec[:g0]+grid(rep['cards'])+textbox(rep['cards'])+sec[g1:]
    c0=sec.index('<div class="cands">'); c1=c0
    depth=0
    for t in re.finditer(r'<div|</div>',sec[c0:]):
        depth+=1 if t.group()=='<div' else -1
        if depth==0: c1=c0+t.end();break
    sec=sec[:c0]+cand(d,rep)+sec[c1:]
    k=sec.find('<details class="more"')
    if k>=0: sec=sec[:k]+sec[endmore(sec,k):]
    sec=sec[:-len('</section>')]+more(d,rep)+'</section>'
    return sec
for d,sid in AN.items():
    if sid in secs and d!='Robin': secs[sid]=patch(d,secs[sid])
# Robin: post-ban list now exists
sec=secs['robin']
a=sec.index('<div class="dbadge">'); b=sec.index('<div class="meta">',a); chunk=sec[a:b]
sec=sec[:a]+badge('Robin')+'</div>'+chunk[len(chunk.rstrip()):]+sec[b:]
om0=sec.index('<div class="meta">'); om1=sec.index('</div>',om0)+6; oldmeta=sec[om0:om1]; sec=sec[:om0]+sec[om1:]
w0=sec.index('<p class="note warn">'); w1=sec.index('</p>',w0)+4
rr=[r for r in by['Robin'] if r['au']=='J999'][0]   # 12/10: SG Championship top 4 is the main list
sec=sec[:w0]+f'<p class="note">{T(*ROBIN_NOTE)}</p><div class="meta">{listmeta(rr)}<span>{T("来源","Source","出典")}：{SRC6["egman"]}</span></div><h3 class="best">{T("最佳 50 张 + 领航卡","Best 50 + leader","ベスト50枚＋リーダー")}</h3>{grid(rr["cards"])}{textbox(rr["cards"])}{cand("Robin",rr)}<p class="note">{T("下面是之前收的福冈 3on3 和欧洲牌表照片说明，仅作参考。","Below: the earlier Fukuoka 3on3 and European list notes, for reference.","以下は以前の福岡3on3と欧州のレシピ写真メモ（参考）。")}</p>'+oldmeta+sec[w1:]
sec=sec[:-len('</section>')]+more('Robin',rr)+'</section>'
secs['robin']=sec
# new sections
NEWSEC=[r['deck'] for r in rows if AN[r['deck']] not in secs and by[r['deck']]]
for d in NEWSEC:
    if d not in NEWNOTE: NEWNOTE[d]=autonote(d,pick(d))
    rep=pick(d); n=len(by[d])
    secs[AN[d]]=(f'<section id="{AN[d]}" class="deck" style="{cvars(d)}"><div class="hrow">{thumb(d,"lthumb")}<h2>{DN[d][0]} <small class="lid">{DN[d][1]}</small></h2>{badge(d)}</div>'
      f'<div class="meta">{listmeta(rep)}<span>{T("来源","Source","出典")}：{SRC6[rep.get("src","optd")]}</span><span>{T(f"共 {n} 份牌表",f"{n} lists",f"レシピ {n} 件")}</span></div>'
      f'<p class="note">{T(*NEWNOTE[d])}</p><h3 class="best">{T("最佳 50 张 + 领航卡","Best 50 + leader","ベスト50枚＋リーダー")}</h3>{grid(rep["cards"])}{textbox(rep["cards"])}{cand(d,rep)}{more(d,rep)}</section>')
exec(open(os.path.join(HERE,'page_assemble.py'),encoding='utf-8').read())   # index section, hero, nav, all-lists table -> writes PAGE
