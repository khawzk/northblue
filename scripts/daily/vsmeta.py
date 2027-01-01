"""VS META grid on every guide page: leader vs the 15 most-played leaders, from data/metahub.json. Run through update.py.
Replaces the block between <!-- vsmeta:start --> and <!-- vsmeta:end --> on each page in PAGES."""
import json, math, sys, re, os

from decks import DN, key, ROOT


def name(i): k = key(i); return DN[k][0] if k else i


# page, leader, where to insert ('after:<section id>' or 'before:<section id>'), section markup style
PAGES = [("guides/p-enel/index.html","OP15-058","before:data","ch"),
         ("guides/pk-gunko/index.html","OP18-060","after:verdict","block"),
         ("guides/gp-franky/index.html","OP18-021","after:verdict","block"),
         ("guides/gy-robin/index.html","EB05-010","after:verdict","block"),
         ("guides/ru-karoo/index.html","OP18-001","after:verdict","block"),
         ("guides/p-kaido/index.html","OP17-058","after:verdict","block"),
         ("guides/rocks-vs-buggy/index.html","OP17-039","before:data","ch"),
         ("guides/by-spandam/index.html","OP18-079","after:verdict","ch"),
         ("guides/r-law/index.html","OP14-001","after:verdict","ch"),
         ("guides/rg-luffy/index.html","OP13-001","after:verdict","ch")]

CSS = """<style>
html[lang="en"] #vsmeta .zh,html:not([lang="en"]) #vsmeta .en{display:none!important}
.nbv{--t-bg:#fff;--t-ink:#0f1720;--t-mut:#5d6977;--t-rule:#dfe3e8;--fav:#0f8a50;--unf:#c62a35;--evn:#5d6977;--favt:rgba(15,138,80,.07);--unft:rgba(198,42,53,.07);--evnt:rgba(93,105,119,.05)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .nbv{--t-bg:#111c2d;--t-ink:#e8edf3;--t-mut:#97a3b3;--t-rule:#233149;--fav:#4cc786;--unf:#ff6b6b;--evn:#97a3b3;--favt:rgba(76,199,134,.08);--unft:rgba(255,107,107,.08);--evnt:rgba(151,163,179,.05)}}
:root[data-theme="dark"] .nbv{--t-bg:#111c2d;--t-ink:#e8edf3;--t-mut:#97a3b3;--t-rule:#233149;--fav:#4cc786;--unf:#ff6b6b;--evn:#97a3b3;--favt:rgba(76,199,134,.08);--unft:rgba(255,107,107,.08);--evnt:rgba(151,163,179,.05)}
.nbv{color:var(--t-ink)}
.nbv .vh{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin:0 0 26px;align-items:stretch}
.nbv .hb{position:relative;aspect-ratio:2;border-radius:10px;overflow:hidden;border:1px solid var(--t-rule)}
.nbv .hb::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(10,18,30,.55) 0%,rgba(10,18,30,0) 45%)}
.nbv .hn{position:absolute;z-index:2;left:16px;bottom:12px;color:#fff}
.nbv .hn b{display:block;font:400 34px/1 "Bebas Neue",Impact,sans-serif;letter-spacing:.04em}
.nbv .hn i{font:normal 11px "JetBrains Mono",ui-monospace,monospace;opacity:.85}
.nbv .vst{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.nbv .vst>div{border:1px solid var(--t-rule);border-radius:10px;padding:12px 16px;display:flex;flex-direction:column;justify-content:center;min-width:0;background:var(--t-bg)}
.nbv .vst>div>span{font-size:11px;color:var(--t-mut);letter-spacing:.1em}
.nbv .vst b{font:400 32px/1.05 "Bebas Neue",Impact,sans-serif;letter-spacing:.03em}
.nbv .vst small{font-size:11px;color:var(--t-mut)}
.nbv .vbar{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px 16px;margin:0 0 12px}
.nbv .vbar h3{margin:0;font-size:16px;font-weight:900}
.nbv .vchips{display:flex;gap:6px;flex-wrap:wrap}
.nbv .vchips>span{font-size:12px;font-weight:700;border:1px solid currentColor;border-radius:999px;padding:1px 10px}
.nbv .fav{color:var(--fav)}.nbv .unf{color:var(--unf)}.nbv .evn{color:var(--evn)}
.nbv .vg{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;list-style:none;margin:0;padding:0}
.nbv .vg li{position:relative;border-radius:10px;overflow:hidden;min-width:0;border:1px solid var(--t-rule);background:linear-gradient(180deg,var(--t-bg) 55%,var(--evnt) 100%),var(--t-bg);transition:box-shadow .2s,transform .2s}
.nbv .vg li.fav{background:linear-gradient(180deg,var(--t-bg) 50%,var(--favt) 100%),var(--t-bg)}
.nbv .vg li.unf{background:linear-gradient(180deg,var(--t-bg) 50%,var(--unft) 100%),var(--t-bg)}
.nbv .vg li:hover{box-shadow:0 10px 22px -14px rgba(11,37,69,.45);transform:translateY(-2px)}
.nbv .ban{position:relative;aspect-ratio:1.6;overflow:hidden;border-bottom:3px solid var(--t-rule)}
.nbv li.fav .ban{border-bottom-color:var(--fav)}.nbv li.unf .ban{border-bottom-color:var(--unf)}
.nbv .ban img{transition:scale .5s ease}.nbv .vg li:hover .ban img{scale:1.05}
.nbv .vb{padding:8px 10px 10px}
.nbv .vb b{display:block;color:var(--t-ink);font-size:13.5px;font-weight:900;line-height:1.3}
.nbv .vb b i{font:normal 10px "JetBrains Mono",ui-monospace,monospace;color:var(--t-mut);margin-left:5px;font-weight:400}
.nbv .vp{display:block;font:400 32px/1 "Bebas Neue",Impact,sans-serif;letter-spacing:.02em;margin-top:4px}
.nbv .vn{display:block;font-size:11px;color:var(--t-mut)}
.nbv .vs{display:block;font:11px/1.5 "JetBrains Mono",ui-monospace,monospace;color:var(--t-mut)}
.nbv .vfoot{font-size:12px;color:var(--t-mut);margin:12px 0 0}
@media (max-width:900px){.nbv .vg{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:560px){.nbv .vh{grid-template-columns:1fr;gap:8px}.nbv .vst{gap:6px}.nbv .vst b{font-size:26px}.nbv .vst>div{padding:8px 12px}
 .nbv .vg{gap:6px}.nbv .vb{padding:5px 6px 8px}.nbv .vb b{font-size:11.5px}.nbv .vb b i{display:none}.nbv .vp{font-size:25px}.nbv .vs{font-size:9.5px}.nbv .vn{font-size:10px}}
@media (prefers-reduced-motion:reduce){.nbv .ban img,.nbv .vg li{transition:none}}
</style>"""

BASEF={"OP18-060":[33,39],"OP17-039":[56,15],"OP09-042":[57,32],"OP18-021":[56,15],"ST10-002":[48,19],"OP18-079":[30,22],
 "OP15-058":[48,15],"OP14-001":[30,29],"OP13-001":[37,33],"EB05-010":[45,17],"OP18-041":[38,24],"OP18-022":[52,31],"OP13-004":[26,28],
 "ST30-001":[20,18],"OP18-001":[21,23],"OP09-081":[50,26],"OP17-058":[48,32],"OP10-003":[46,22]}   # face centre (x%,y%) on BASE art, measured by hand; other leaders use FACE
FACE=[45,25]
def img(i,z,ar,alt="",head=False):
    f=BASEF.get(i,FACE); cy,mx=(32,170) if head else (45,300)
    return (f'<div class="{{cls}}" data-crop="{z}" data-ar="{ar}" data-cy="{cy}" data-max="{mx}" data-f="{f[0]},{f[1]}">'
            f'<img src="https://wsrv.nl/?url=asia-en.onepiece-cardgame.com/images/cardlist/card/{i}.png&amp;w=480&amp;output=jpg" '
            f'onerror="this.onerror=null;this.src=\'../../cards/{i}.jpg\'" alt="{alt}" loading="lazy">')
def art(i):
    aa=sorted(x for x in os.listdir(os.path.join(ROOT,"aa")) if x.startswith(i+"_p"))
    return "../../aa/"+aa[-1] if aa else "../../cards/"+i+".jpg"
def pct(w,n): return 100.0*w/n if n else 0.0
def cls(w,n):
    p=w/n; se=math.sqrt(p*(1-p)/n); 
    return "fav" if p-1.96*se>0.5 else ("unf" if p+1.96*se<0.5 else "evn")

def block(d, ld, style):
    L=d["leaders"][ld]; me=name(ld)
    opps=[t[0] for t in d["top"] if t[0]!=ld and t[0] in L["hh"] and key(t[0])][:15]
    rows=[]; cnt={"fav":0,"evn":0,"unf":0}
    for o in opps:
        n,w,n1,w1,n2,w2=L["hh"][o]; c=cls(w,n); cnt[c]+=1
        rows.append(f'<li class="{c}">'+img(o,175,1.6).replace("{cls}","ban")+f'</div><div class="vb"><b>{name(o)}<i>{o}</i></b>'
                    f'<span class="vp {c}">{pct(w,n):.1f}%</span><span class="vn">{n:,} <span class="zh">局</span><span class="en">games</span></span>'
                    f'<span class="vs"><span class="zh">先</span><span class="en">1st</span> {pct(w1,n1):.0f}% · <span class="zh">后</span><span class="en">2nd</span> {pct(w2,n2):.0f}%</span></div></li>')
    n=L["n"]; fn=L["fw"]+L["fl"]; sn=L["sw"]+L["sl"]
    sec_open = f'<section class="{style}" id="vsmeta"><div class="in">'
    h2 = ('<div class="sh"><h2><span class="e">VS META</span><span class="z"><span class="zh">对环境前 15 名</span><span class="en">Against the 15 most played</span></span></h2></div>')
    head=(f'<div class="vh">'+img(ld,125,2,me,True).replace("{cls}","hb")+f'<div class="hn"><b>{me}</b><i>{ld}</i></div></div><div class="vst">'
          f'<div><span class="zh">胜率</span><span class="en">Win rate</span><b>{pct(L["w"],n):.1f}%</b><small>±{196*math.sqrt(L["w"]/n*(1-L["w"]/n)/n):.1f}</small></div>'
          f'<div><span class="zh">对局数</span><span class="en">Games</span><b>{n:,}</b><small><span class="zh">天梯</span><span class="en">ladder</span></small></div>'
          f'<div><span class="zh">先攻</span><span class="en">Going 1st</span><b>{pct(L["fw"],fn):.1f}%</b><small>{fn:,} <span class="zh">局</span><span class="en">games</span></small></div>'
          f'<div><span class="zh">后攻</span><span class="en">Going 2nd</span><b>{pct(L["sw"],sn):.1f}%</b><small>{sn:,} <span class="zh">局</span><span class="en">games</span></small></div>'
          '</div></div>')
    bar=(f'<div class="vbar"><h3><span class="zh">{me} 对环境出场最多的 15 个领航卡</span><span class="en">{me} vs the 15 most-played leaders</span></h3><div class="vchips">'
         f'<span class="fav">{cnt["fav"]} <span class="zh">优势</span><span class="en">favored</span></span>'
         f'<span class="evn">{cnt["evn"]} <span class="zh">均势</span><span class="en">even</span></span>'
         f'<span class="unf">{cnt["unf"]} <span class="zh">劣势</span><span class="en">unfavored</span></span></div></div>')
    foot=(f'<p class="vfoot"><span class="zh">METAHUB 天梯 {d["from"][5:].replace("-","/")}–{d["updated"][5:].replace("-","/")}，{me} 视角。误差范围整段在 50% 以上才算优势，整段在 50% 以下才算劣势。</span>'
          f'<span class="en">METAHUB ladder {d["from"]} to {d["updated"]}, from {me}\'s side. Favored or unfavored only when the margin of error stays clear of 50%.</span></p>')
    return ("<!-- vsmeta:start -->\n"+sec_open+"\n"+CSS+"\n"+h2+'\n<div class="nbv">'+head+bar+'<ul class="vg">'+"".join(rows)+"</ul>"+foot+"</div>\n</div></section>\n<!-- vsmeta:end -->\n")

def apply(d):
    for path,ld,where,style in PAGES:
        f=os.path.join(ROOT,path)
        if ld not in d["leaders"]: print("vsmeta: no ladder data for",ld,"- page left as is"); continue
        s=open(f,encoding="utf-8").read()
        b=block(d,ld,style); old=re.search(r"<!-- vsmeta:start -->.*?<!-- vsmeta:end -->\n?",s,re.S)
        if old: s=s[:old.start()]+b+s[old.end():]
        else:                                     # first run on a new guide page
            mode,sid=where.split(":"); m=re.search(r'<section[^>]*id="%s"'%sid,s); assert m,(path,sid)
            i=m.start() if mode=="before" else s.index("</section>",m.start())+len("</section>")
            s=s[:i]+("" if mode=="before" else "\n")+b+s[i:]
        open(f,"w",encoding="utf-8").write(s)
