# 网站数据

`scripts/daily/update.py` 每天读写这里，再生成页面。全部是公开赛事和天梯数据。

| 文件 | 内容 | 谁写 |
| --- | --- | --- |
| `lists.json` | 上位牌表，每行一份 | 自动追加 |
| `results.json` | 大赛名次（算指数的成绩分），每行一条 | 自动追加 |
| `metahub.json` | METAHUB 天梯快照（VS META 格子、出场率） | 自动覆盖 |
| `leaders.json` | 领航卡卡号 → 叫法；没见过的会自动取名，叫法不对就改这里 | 自动 + 手改 |
| `reports.json` | 玩家战报合计：卡组 → [胜, 局] | 手改 |
| `config.json` | 数据网址、指数权重；换新弹 / 新禁限卡表时改 | 手改 |
| `events/*.json` | 自动来源抓不到的大赛，一场一个文件 | 手动添加 |

## 补一场大赛

新建 `events/<日期>-<名称>.json`，合并到 `main` 后网站自动重算。重复的不会算两次。

```json
[{"date": "2027-01-10", "cty": "JP", "name": "CS 26-27 Season 3 エリア大会 福岡", "short": "CS Fukuoka", "host": "Bandai",
  "top": [{"place": 1, "player": "名字", "leader": "OP17-039", "deck": "OP17-039*1,OP17-040*4,…"}]}]
```

- `cty`：JP HK MY SG TW PH TH ID KR VN。欧美和简中比赛不收（禁限卡表 / 卡池不同）。
- `name` 含 Coliseum 按最高级算；含 エリア大会、Regional、區域決賽、Championship、1on1 按 CS 级算；其余只收牌表，不算分。
- `deck` 连领航卡共 51 张，没有牌表就留空字符串，只算名次。
