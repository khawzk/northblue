REP={'Buggy':('Aruta',None),'Rocks':('Mean',None),'Enel':('Ohm',None),'Law':('Edvan Teh',None),'RG Luffy':('Y0-x',None),'RP Luffy':('TeeHanYong',None),'Franky':('shohei',None),'Spandam':('さかのこ',None),'Rosinante':('Ren',None),'G Luffy':('aru_3739',None),'R Luffy':('ajie',None),'Gunko':('Brian Law',None),
 'G Shanks':('Riotarou',None),'Sugar':('Mokuzon',None),'Betty':('ichiro',None),'Kaido':('Jeep',None),'GB Luffy':('Dofi',None),'Yamato':('136',None),'MAS':('Ivan Ho',None),'Sabo':('TIGHT',None),'Ace Luffy':('Taiki',None),'Karoo':('purukoking',None),'Imu':('Tere',None),
 'Y Enel':('Kyohe','12/06'),'Linlin':('mayaluka',None),'Shirahoshi':('Sakuya',None),'Hancock':('Chonchi',None),'Teach':('あをみん',None)}
SRC6={'egman':'<a href="https://deckbuilder.egmanevents.com/optcg/tournaments?format=OP18">Egman</a>','optd':'<a href="https://onepiecetopdecks.com/">onepiecetopdecks</a>'}
RPN=('转载牌表，北海工作室还没研究这副，原样照搬，供想玩的人参考。','Reposted as-is; North Blue has not studied this deck yet.','そのまま転載。北海工作室ではまだ研究していない。')
def J(a,b): return tuple(x+' '+y for x,y in zip(a,b))
NEWNOTE={
'Franky':('东京 CS Day1 冠军 shohei 的牌表（瑞士轮 12-0）。东京 Day2 前八有 4 副 GP Franky（其中两副四强），12/02–12/06 日本店赛有 10 个冠军。马来西亚 Coliseum 也有一副季军、一副八强，大阪 CS 两副四强。',
 'Tokyo CS Day 1 winner shohei\'s list (12-0 in Swiss). Four GP Franky made the Tokyo Day 2 top 8 (two in the top 4), and it won 10 Japanese shop events from 12/02 to 12/06. It also took 3rd and a top 8 at the Malaysia Coliseum and two top 4s at the Osaka CS.',
 '東京CS Day1優勝shoheiさんのレシピ（スイス12-0）。東京Day2のベスト8にGP Frankyが4人（うち2人ベスト4）、12/02〜12/06の日本の店舗大会で優勝10回。マレーシア・コロシアムでも3位とベスト8、大阪CSでベスト4が2人。'),
'Spandam':('东京 CS Day2 冠军さかのこ的牌表。决赛赢 Y Enel (OP05-098)，亚军 Kyohe 全天两场败局都输给 BY Spandam。日本店赛另有 2 个冠军（11/29、12/03）。12/12 广岛 CS 四强，12/13 吉隆坡 CS 冠军 GoddogTH（12-1）。',
 'Tokyo CS Day 2 winner さかのこ\'s list. It beat Y Enel (OP05-098) in the final; runner-up Kyohe\'s only two losses that day were both to BY Spandam. Two more Japanese shop wins (11/29, 12/03). Top 4 at the Hiroshima CS (12/12) and the Kuala Lumpur CS title for GoddogTH (12-1) on 12/13.',
 '東京CS Day2優勝さかのこさんのレシピ。決勝でY Enel (OP05-098)に勝利。準優勝Kyoheさんのこの日の2敗はどちらもBY Spandam。日本の店舗大会でも優勝2回（11/29、12/03）。12/12広島CSベスト4、12/13クアラルンプールCS優勝GoddogTH（12-1）。'),
'Sabo':('东京 CS Day1 八强 TIGHT 的牌表，是 11/28 之后第一份 RK Sabo 上位牌表。之前的禁限前牌表收在下面。',
 'Tokyo CS Day 1 top-8 list by TIGHT, the first RK Sabo top list since 11/28. The earlier pre-ban list is collapsed below.',
 '東京CS Day1ベスト8のTIGHTさんのレシピ。11/28以降初のRK Sabo上位レシピ。以前の禁止制限前レシピは下に。'),
'RG Luffy':('广岛 CS（12/12）冠军 Y0-x 的牌表（11-1）：Koby ×4、SEC Luffy OP18-118 ×4、10 费 Shanks ×2。同一周泰国 Final 冠军 Kong_RedRabbit、吉隆坡 CS 四强 Jeremy、吉隆坡 Flagship Battle EX 四强和八强各一副。之前的主牌表（香港 Coliseum 季军 Kong_RedRabbit）收在下面。',
 'Hiroshima CS (12/12) winner Y0-x\'s list (11-1): Koby ×4, SEC Luffy OP18-118 ×4, 10-cost Shanks ×2. The same week RG Luffy also won the Thailand Final (Kong_RedRabbit), made top 4 at the Kuala Lumpur CS (Jeremy) and took a top 4 and a top 8 at the KL Flagship Battle EX. The previous main list (Kong_RedRabbit, 3rd at the Hong Kong Coliseum) is collapsed below.',
 '広島CS（12/12）優勝Y0-xさんのレシピ（11-1）：コビー×4、SECルフィOP18-118×4、10コストシャンクス×2。同じ週にタイ・ファイナル優勝（Kong_RedRabbit）、クアラルンプールCSベスト4（Jeremy）、KLフラッグシップバトルEXでもベスト4とベスト8。以前のメイン（香港コロシアム3位Kong_RedRabbit）は下に。'),
'RP Luffy':('马来西亚 Coliseum 亚军 TeeHanYong 的牌表（13-2）。日本 EGB 12/03、12/04 各有一个冠军。',
 'Malaysia Coliseum runner-up TeeHanYong\'s list (13-2). It also won Japanese EGB events on 12/03 and 12/04.',
 'マレーシア・コロシアム準優勝TeeHanYongさんのレシピ（13-2）。日本のEGBでも12/03・12/04に優勝。'),
'Rocks':('马来西亚 Coliseum 季军 Mean 的牌表。香港 Coliseum 也有一副第四、一副八强，香港 Fest Championship 四强，中国区域赛亚军和第三，东京 CS Day1 八强一副。',
 'Malaysia Coliseum 3rd-place list by Mean. B Rocks also took 4th and a top 8 at the Hong Kong Coliseum, a top 4 at the Hong Kong Fest Championship, 2nd and 3rd at the China regional, and a top 8 at Tokyo CS Day 1.',
 'マレーシア・コロシアム3位Meanさんのレシピ。香港コロシアムでも4位とベスト8、香港Fest Championshipベスト4、中国地区大会2位・3位、東京CS Day1ベスト8。'),
'MAS':('香港 Flagship Battle EX 八强 Ivan Ho 的牌表（11/28），是 11/28 之后第一份 B Ms. All Sunday 上位牌表。12/04 日本店赛另有 2 个冠军（没有公开牌表）。',
 'Ivan Ho\'s top-8 list from the Hong Kong Flagship Battle EX (11/28), the first B Ms. All Sunday top list since 11/28. It also won two Japanese shop events on 12/04 (lists not public).',
 '香港フラッグシップバトルEXベスト8のIvan Hoさん（11/28）。11/28以降初のB Ms. All Sunday上位レシピ。12/04には日本の店舗大会でも優勝2回（レシピ非公開）。'),
'Y Enel':('东京 CS Day2 亚军 Kyohe 的牌表。全天 10-2：赢 B Buggy 5 次、GP Franky 3 次，两场败局都是 BY Spandam（含决赛）。日本店赛另有 2 个冠军（Kyohe 12/03、Shibata 12/06）。',
 'Tokyo CS Day 2 runner-up Kyohe\'s list. 10-2 on the day: 5 wins over B Buggy and 3 over GP Franky; both losses were to BY Spandam, including the final. Two more Japanese shop wins (Kyohe 12/03, Shibata 12/06).',
 '東京CS Day2準優勝Kyoheさんのレシピ。この日10-2：B Buggyに5勝、GP Frankyに3勝、2敗はどちらもBY Spandam（決勝含む）。日本の店舗大会でも優勝2回（Kyohe 12/03、Shibata 12/06）。'),
'Linlin':('新加坡地区赛（BCF 1on1）八强 mayaluka 的牌表（8-3）。赢 GP Franky 3 次，输 RG Luffy 2 次，八强输给 GY Robin。',
 'Singapore regional (BCF 1on1) top-8 list by mayaluka (8-3). Beat GP Franky three times, lost to RG Luffy twice, and lost to GY Robin in the top 8.',
 'シンガポール地区大会（BCF 1on1）ベスト8のmayalukaさん（8-3）。GP Frankyに3勝、RG Luffyに2敗、ベスト8でGY Robinに敗退。'),
'Shirahoshi':J(('日本店赛冠军 Sakuya，4-0（12/05）。','Japan shop-event winner Sakuya, 4-0 (12/05).','日本の店舗大会優勝Sakuyaさん、4-0（12/05）。'),RPN),
'Hancock':J(('日本 Flagship 冠军 Chonchi（12/06）。','Japan Flagship winner Chonchi (12/06).','日本のフラッグシップ優勝Chonchiさん（12/06）。'),RPN),
'Teach':J(('广岛 CS（12/12）八强あをみん的牌表。12/09–12/12 日本、菲律宾店赛 4 个冠军，吉隆坡 Flagship Battle EX 八强一副。','Hiroshima CS (12/12) top-8 list by あをみん. Four shop wins in Japan and the Philippines 12/09–12/12 and a top 8 at the KL Flagship Battle EX.','広島CS（12/12）ベスト8のあをみんさんのレシピ。12/09〜12/12に日本・フィリピンの店舗大会で優勝4回、KLフラッグシップバトルEXでもベスト8。'),RPN),
}
ROBIN_NOTE=('新加坡 BCF Championship 1on1 四强 J999 的牌表（10-2）。另一份是香港 Flagship Battle EX 亚军南庭茂。日本 12/05–12/09 的 Flagship 有 3 个 GY Robin 冠军（牌表未公开）。','J999\'s top-4 list from the Singapore BCF Championship 1on1 (10-2). The other is 南庭茂\'s, runner-up at the Hong Kong Flagship Battle EX. GY Robin also won three Japanese Flagships 12/05–12/09 (lists not published).','シンガポールBCF Championship 1on1ベスト4のJ999さん（10-2）。もう1件は香港フラッグシップバトルEX準優勝の南庭茂さん。日本でも12/05〜12/09のフラッグシップで緑黄ロビンが3回優勝（レシピ非公開）。')

CTN={'JP':'日本','PH':'菲律宾','MY':'马来西亚','HK':'香港','SG':'新加坡','TH':'泰国'}
def autonote(d,r):   # new leader with no hand-written note yet
    c=CTN.get(r['cty'],r['cty']); r={**r,**{k:H.escape(r[k]) for k in ('tn','host','pl','au')}}
    return J((f"{c} {r['tn']}（{r['host']}）{r['pl']}：{r['au']}（{r['date']}）。",f"{r['tn']} ({r['host']}, {r['cty']}) {r['pl']}: {r['au']} ({r['date']}).",f"{r['tn']}（{r['host']}）{r['pl']}：{r['au']}さん（{r['date']}）。"),RPN)
