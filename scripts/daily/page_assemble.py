import datetime as _dt
UPD=IX['last']   # data date, so a day with no new data leaves the page unchanged
LAST=IX['last'][5:].replace('-','/'); RF=IX['rec_from'][5:].replace('-','/')
MHF=IX['mh_from'][5:].replace('-','/'); MHT=IX['mh_to'][5:].replace('-','/'); MHG=f"{IX['mh_games']:,}"
order=[r['deck'] for r in rows]
assert all(AN[d] in secs for d in order),[d for d in order if AN[d] not in secs]
PRE={d for d in by if by[d] and all(x.get('pre') for x in by[d])}
lis=''
for i,r in enumerate(rows,1):
    d=r['deck']
    wl=f'{r["pw"]}-{r["pg"]-r["pw"]}' if r['pg'] else T('无','none','なし')
    tlab=f'{r["ow"]}/{r["og"]}' if r['og'] else '–'
    conf={'中':T('中','Med','中'),'低':T('低','Low','低')}[r['conf']]
    dv={k:(v if v is not None else -1) for k,_,v in dims(r)}
    chip=f'<span class="chip pre">{T("禁限前","Pre-ban","禁止制限前")}</span>' if d in PRE else ''
    lis+=(f'<li class="lb" style="{cvars(d)}" data-total="{r["idx"]}" data-res="{dv["res"]}" data-cap="{dv["cap"]}" data-pr="{dv["pr"]}" data-rec="{dv["rec"]}">'
      f'<span class="rk">{i}</span><a class="who" href="#{AN[d]}">{thumb(d)}<span class="nm"><b>{DN[d][0]}</b><small>{DN[d][1]}</small>{chip}</span></a>'
      f'<div class="tot"><b>{r["idx"]}</b><span>{T("总分","Total","総合")}</span></div>{meters(r)}'
      f'<div class="foot"><span>{T("胜-负","W-L","勝-敗")} <b>{wl}</b></span><span>{T("牌表","Lists","レシピ")} <b>{len(by[d])}</b></span></div></li>')
sorts=[('total',T('总分','Total','総合')),('res',T('成绩','Results','成績')),('cap',T('上限','Ceiling','上限')),('pr',T('出场','Play rate','使用率')),('rec',T('近况','Recent','直近'))]
sortbar='<div class="sort" role="group"><span class="sl">'+T('排序','Sort by','並び替え')+'</span>'+''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if k=="total" else "false"}">{lab}</button>' for k,lab in sorts)+'</div>'
NR=IX['reports']
how=T(
f'<p><b>指数 = 70% 亚洲大赛成绩 + 20% 高手胜率 + 10% 出场率</b>，三项都换算成 0–100 分再加权。成绩按时间衰减（7 天减半）。每天自动重算，数据到 {LAST}。</p>'
f'<p><b>成绩：</b>11/28 亚洲禁卡表之后的上位名次，按赛事规模给分。冠军分量最重。Coliseum（1,100 人以上）冠军 15、四强 6、八强 3、十六强 1.5；CS 地区赛（大阪、东京、广岛、吉隆坡）和同级比赛（各地 Fest Championship）冠军 10、亚军 6、四强 3、八强 1.5。同一场比赛里同一卡组有好几副进前 8，最好的那副算全分，其余每副只算四分之一，免得一场比赛就把一个卡组推上去。简中比赛卡池不同，不算。3on3 冠军 2。店赛、Flagship、EGB 的冠军不算分（日本店赛太多，会把人多的卡组堆高），只在牌表里收录。同一场比赛不同来源的名次只算一次。越近的比赛分量越重：每过 7 天分数减半（以最新赛果日 {LAST} 为准），两周前的成绩还剩四分之一。最高的卡组算 100 分。</p>'
f'<p><b>高手胜率（上限）：</b>研究表里 {NR} 份玩家自己发的逐轮战报，只算用这副卡组打的局，不算同门。算法是（胜+10）÷（局+20），样本少的会被拉回 50%（战报大多是赢家发的），40% 算 0 分，80% 算 100 分。没人报战绩的卡组给 50 分。</p>'
f'<p><b>出场率：</b>METAHUB 天梯 {MHF}–{MHT}（禁卡表后，{MHG} 局）前 20 名领航卡的使用占比，最高的算 100 分；天梯数据一更新就跟着换。前 20 名以外的算 0。</p>'
f'<p><b>近况（参考，不算进总分）：</b>只看最近 7 天（{RF}–{LAST}）的成绩分，最高的算 100 分，用来看谁正在起来。</p>'
f'<p><b>不算进来的：</b>欧美比赛（禁卡表不同）；只有名字没有名次的店赛；Leader Party、Pirates Party 这类娱乐赛。</p>',
f'<p><b>Index = 70% Asian major-event results + 20% strong-player win rate + 10% play rate</b>, each scaled to 0–100 before weighting. Results decay with time (half every 7 days). Recomputed automatically every day; data through {LAST}.</p>'
f'<p><b>Results:</b> finishes after the 11/28 Asia ban list, weighted by event size. Titles weigh the most. Coliseum (1,100+ players): 1st 15, top 4 6, top 8 3, top 16 1.5. CS area events (Osaka, Tokyo, Hiroshima, Kuala Lumpur) and events of the same level (Fest Championships): 1st 10, 2nd 6, top 4 3, top 8 1.5. When one deck puts several copies into one top 8, the best counts in full and each other copy a quarter, so one event cannot carry a deck. Simplified-Chinese events use a different card pool and are left out. 3on3: 1st 2. Shop, Flagship and EGB wins score nothing (Japan has so many that they pile up for popular decks); their lists are still collected. The same finish reported by two sources counts once. Newer events weigh more: points halve every 7 days before the newest result ({LAST}), so a two-week-old finish keeps a quarter. The top deck scores 100.</p>'
f'<p><b>Strong-player win rate (ceiling):</b> {NR} round-by-round reports posted by players, counting only games played with that deck and skipping mirrors. Formula (W+10)/(G+20), which pulls small samples back toward 50% (most reports come from winners); 40% = 0, 80% = 100. Decks with no reports get 50.</p>'
f'<p><b>Play rate:</b> share of the METAHUB ladder top 20 leaders, {MHF}–{MHT} (post-ban, {MHG} games); the highest share scores 100. Refreshed whenever the ladder data is. Leaders outside the top 20 score 0.</p>'
f'<p><b>Recent (reference, not in the total):</b> results points from the last 7 days ({RF}–{LAST}) only; the top deck scores 100. It shows who is on the rise.</p>'
f'<p><b>Left out:</b> Western events (different ban list), shop events with no placing, and casual formats such as Leader Party and Pirates Party.</p>',
f'<p><b>指数 = アジア大型大会の成績70% + 上位プレイヤー勝率20% + 使用率10%</b>。各項目を0〜100点に換算して加重。成績は時間で減衰（7日で半分）。毎日自動で再計算、{LAST}までのデータ。</p>'
f'<p><b>成績：</b>11/28アジア禁止制限以降の上位入賞を大会規模で配点。優勝を最も重視。コロシアム（1,100人以上）優勝15・ベスト4 6・ベスト8 3・ベスト16 1.5。CSエリア大会（大阪・東京・広島・クアラルンプール）と同格の大会（各地Fest Championship）優勝10・準優勝6・ベスト4 3・ベスト8 1.5。同じ大会で同じデッキが複数入賞した場合、最上位は満点、残りは1/4ずつ（1大会でデッキが押し上げられないように）。簡体字中国語版の大会はカードプールが違うため除外。3on3優勝2。店舗大会・フラッグシップ・EGBの優勝は点数なし（日本の店舗大会が多く、使用者の多いデッキに偏るため）。レシピは掲載。同じ大会の同じ入賞は出典が複数でも1回。新しい大会ほど重く、最新の結果日（{LAST}）から7日ごとに点数が半分になる（2週間前の成績は1/4）。最高のデッキを100点。</p>'
f'<p><b>上位プレイヤー勝率（上限）：</b>プレイヤー本人の対戦報告{NR}件から、そのデッキを使った試合のみ（ミラー除く）。式は（勝+10）÷（試合+20）で、少ないサンプルは50%寄りに補正（報告は勝者が多いため）、40%で0点・80%で100点。報告なしは50点。</p>'
f'<p><b>使用率：</b>METAHUBラダー{MHF}〜{MHT}（禁止制限後、{MHG}試合）上位20リーダーの使用割合、最大を100点。ラダーのデータ更新に合わせて更新。上位20外は0点。</p>'
f'<p><b>直近（参考・総合に含めない）：</b>直近7日間（{RF}〜{LAST}）の成績点のみ。最大を100点。伸びているデッキを見るため。</p>'
f'<p><b>含めないもの：</b>欧米の大会（禁止制限が違うため）、順位のない店舗大会、リーダーパーティー等のカジュアル大会。</p>','div')
note=T(f'只算 11/28 亚洲禁卡表之后的比赛，数据到 {LAST}，每天自动更新。总分 = 70% 亚洲大赛成绩（7 天减半）+ 20% 上限 + 10% 出场；近况（最近 7 天）只做参考，不算进总分。分数 70 以上是绿色，40 以下是灰色。禁限前领航卡在 11/28 后没有成绩，仅供参考。',
 f'Only events after the 11/28 Asia ban list, data through {LAST}, updated daily. Total = 70% Asian major-event results (halving every 7 days) + 20% ceiling + 10% play rate; Recent (last 7 days) is for reference and not in the total. 70+ is green, below 40 grey. Pre-ban-only leaders have no results since 11/28; reference only.',
 f'11/28アジア禁止制限以降の大会のみ、{LAST}までのデータ、毎日自動更新。総合 = アジア大型大会の成績70%（7日で半減）+ 上限20% + 使用率10%。直近（7日間）は参考で総合に含めない。70以上は緑、40未満はグレー。禁止制限前のみのリーダーは11/28以降の成績がなく参考のみ。')
idxsec=f'<section id="index"><div class="ihead"><h2>{T("OP-18 强度指数","OP-18 strength index","OP-18 強さ指数")}</h2>{sortbar}</div><p class="note">{note}</p>\n<ol class="board">{lis}</ol>\n<details><summary>{T("怎么算的","How it is calculated","計算方法")}</summary><div class="how">{how}</div></details></section>'
secs['index']=idxsec
# all lists
at=''
for r in sorted(A,key=lambda r:(-dkey(r),r['cty'],r['d'])):
    d=r['d']
    at+=f'<tr><td class="dk"><a href="#{AN[d]}">{dots(d)}{DN[d][0]} <small class="lid">{DN[d][1]}</small></a></td><td>{T(*CTY[r["cty"]])}</td><td class="n">{r["date"]}</td><td>{H.escape(TN.get(r["tn"],r["tn"]))} · {H.escape(r["host"])}</td><td>{H.escape(r["au"])}</td><td>{H.escape(r["pl"])}</td></tr>'
al=secs['all']; nl=len(A)
al=re.sub(r'全部 \d+ 份牌表',f'全部 {nl} 份牌表',al); al=re.sub(r'All \d+ lists',f'All {nl} lists',al); al=re.sub(r'全\d+件のレシピ',f'全{nl}件のレシピ',al)
al=al.replace('onepiecetopdecks 收录的全部上位牌表（11/28 后为主，禁限前的另有标注）。','onepiecetopdecks 和 Egman（Bandai TCG+ 官方数据）收录的全部亚洲上位牌表（11/28 后为主，禁限前的另有标注），新的在前。').replace('Every top list from onepiecetopdecks (mostly after 11/28; pre-ban lists are marked).','Every Asian top list from onepiecetopdecks and Egman (Bandai TCG+ data), mostly after 11/28 (pre-ban lists are marked), newest first.').replace('onepiecetopdecksの上位レシピすべて（主に11/28以降、禁止制限前は表示あり）。','onepiecetopdecksとEgman（Bandai TCG+データ）のアジア上位レシピすべて（主に11/28以降、禁止制限前は表示あり）、新しい順。')
t0=al.index('<tbody>')+7; t1=al.index('</tbody>'); al=al[:t0]+at+al[t1:]
secs['all']=al
# assemble main
m0=s.index('<main class="wrap">')+len('<main class="wrap">'); m1=s.index('</main>')
body=secs['index']+''.join(secs[AN[d]] for d in order)+secs['all']
s=s[:m0]+body+s[m1:]
# nav
n0=s.index('<nav class="decknav"'); n1=s.index('</nav>',n0)+6
nav='<nav class="decknav" aria-label="decks"><a href="#index">'+T('指数','Index','指数')+'</a>'+''.join(f'<a href="#{AN[d]}">{dots(d)}{DN[d][0]}</a>' for d in order)+'<a href="#all">'+T('全部牌表','All lists','全レシピ')+'</a></nav>'
s=s[:n0]+nav+s[n1:]
# hero
nd=len(order); npre=sum(1 for r in A if r.get('pre')); npost=nl-npre
lede=T(f'当前环境出现过的领航卡都在这里，每个至少一份牌表和一行指数。主体是 11/28 亚洲禁卡表之后的亚洲比赛：Coliseum、各地 Fest Championship、日本和马来西亚 CS、Flagship Battle EX、各地店赛，共 {npost} 份；另有 {npre} 份禁限前的店赛冠军牌表，只用来补齐 11/28 后还没有上位牌表的领航卡，标了“禁限前”。没研究过的卡组标“转载”。每个卡组只列最佳 50 张 + 10 张候补，其他牌表折叠。每天自动更新，数据到 {UPD}。',
 f'Every leader seen in the current format, each with at least one list and an index row. The core is {npost} lists from Asian events after the 11/28 ban list: Coliseums, Fest Championships, the Japan and Malaysia CS, Flagship Battle EX and shop events. {npre} pre-ban shop-winner lists fill in leaders with no top list since 11/28 and are marked "Pre-ban". Decks we have not studied are marked "Repost". Each deck shows the best 50 plus 10 alternates; other lists are collapsed. Updated daily; data through {UPD}.',
 f'現環境で見かけたリーダーをすべて掲載し、各リーダーにレシピ1件以上と指数1行。中心は11/28アジア禁止制限以降のアジアの大会（コロシアム、各地Fest Championship、日本・マレーシアCS、フラッグシップバトルEX、店舗大会）の{npost}件。11/28以降に上位レシピがないリーダーは禁止制限前の店舗大会優勝レシピ{npre}件で補い「禁止制限前」と表示。未研究のデッキは「転載」。各デッキはベスト50枚＋候補10枚のみ表示し、他のレシピは折りたたみ。毎日自動更新、{UPD}までのデータ。')
l0=s.index('<p class="lede">')+len('<p class="lede">'); l1=s.index('</p>',l0)
assert s[l0:l1].count('<span class="t"')==3
s=s[:l0]+lede+s[l1:]
st=f'<dl class="stats"><div><dt>{T("上位牌表","Top lists","上位レシピ")}</dt><dd>{nl}</dd></div><div><dt>{T("领航卡","Leaders","リーダー")}</dt><dd>{nd}</dd></div><div><dt>{T("玩家战报","Player reports","対戦報告")}</dt><dd>{NR}</dd></div><div><dt>{T("更新","Updated","更新")}</dt><dd>{UPD[5:].replace("-","/")}</dd></div></dl>'
d0=s.index('<dl class="stats">'); d1=s.index('</dl>',d0)+5; s=s[:d0]+st+s[d1:]
s=re.sub(r'OP-18 当前环境 \d+ 个领航卡的上位牌表（最佳 50 张 \+ 10 张候补）与北海工作室多维度卡组指数，2026-\d\d-\d\d 更新。',f'OP-18 当前环境 {nd} 个领航卡的上位牌表（最佳 50 张 + 10 张候补）与北海工作室多维度卡组指数，{UPD} 更新。',s)
s=s.replace('.ms{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px 14px;min-width:0}','.ms{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px 14px;min-width:0}')
open(PAGE,'w').write(s)
print('written',len(s),'decks',nd,'lists',nl)
