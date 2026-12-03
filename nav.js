/* 北海工作室：全站侧边导航。电脑（≥1180px）左侧常驻；平板和手机右下角「目录」按钮打开抽屉。
   每页在 </body> 前加 <script src="（相对根目录）nav.js?v=1"></script>。
   新页面上线：在下面 NAV 里加一行（path 用根目录相对路径）。本页目录自动从 section[id] > h2 和 h2[id] 生成。 */
(function () {
  var me = document.currentScript;
  var ROOT = me.src.replace(/nav\.js.*$/, "");
  var C = { R: "#d7262e", G: "#169a5a", U: "#1f62b0", P: "#7a3fa0", K: "#2b2b2b", Y: "#e2b40f" };

  var NAV = [
    { g: "INTEL", zh: "情报", items: [
      { p: "lists/op18/index.html", zh: "OP-18 牌表与指数", en: "OP-18 lists & index", c: ["U", "R"] },
      { p: "reports/op18-meta/index.html", zh: "OP-18 环境报告", en: "OP-18 meta report", c: ["U", "U"] }
    ]},
    { g: "GUIDES", zh: "卡组攻略", items: [
      { p: "guides/p-enel/index.html", zh: "P Enel", en: "P Enel", code: "OP15-058", c: ["P", "P"] },
      { p: "guides/pk-gunko/index.html", zh: "PK Gunko", en: "PK Gunko", code: "OP18-060", c: ["P", "K"] },
      { p: "guides/gp-franky/index.html", zh: "GP Franky", en: "GP Franky", code: "OP18-021", c: ["G", "P"] },
      { p: "guides/gy-robin/index.html", zh: "GY Robin", en: "GY Robin", code: "EB05-010", c: ["G", "Y"] },
      { p: "guides/rocks-vs-buggy/index.html", zh: "B Rocks 对 B Buggy", en: "B Rocks vs B Buggy", code: "OP17-039", c: ["K", "K"] }
    ]},
    { g: "NOT RECOMMENDED", zh: "不推荐", items: [
      { p: "guides/ru-karoo/index.html", zh: "RU Karoo", en: "RU Karoo", code: "OP18-001", c: ["R", "U"] },
      { p: "guides/p-kaido/index.html", zh: "P Kaido", en: "P Kaido", code: "OP17-058", c: ["P", "P"] }
    ]},
    { g: "REPLAYS", zh: "经典对局", items: [
      { p: "matches/ranked-law-rocks/index.html", zh: "R Law 对 B Rocks", en: "R Law vs B Rocks", c: ["R", "K"] },
      { p: "matches/hk-coliseum-r4-enel-buggy/index.html", zh: "P Enel 对 B Buggy", en: "P Enel vs B Buggy", c: ["P", "K"] },
      { p: "matches/hk-coliseum-r2-rocks-buggy/index.html", zh: "B Rocks 对 B Buggy", en: "B Rocks vs B Buggy", c: ["K", "K"] }
    ]},
    { g: "TOOLS", zh: "工具", items: [
      { p: "tools/tcg-plus/index.html", zh: "TCG+ 找赛助手", en: "TCG+ event finder", c: ["U", "U"] }
    ]}
  ];

  var rel = location.href.split("#")[0].split("?")[0].replace(ROOT, "").replace(/(^|\/)$/, "$1index.html");
  function isHere(p) { return rel === p; }
  var atHome = rel === "index.html";

  var css =
    ":root{--nbn-w:248px;--nbn-bg:#fbfbf9;--nbn-ink:#0b1220;--nbn-mut:#6b7686;--nbn-rule:#e3e6ea;--nbn-hi:#c8102e;--nbn-hov:#eef1f4}" +
    "@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--nbn-bg:#0d1522;--nbn-ink:#e8edf3;--nbn-mut:#8b97a8;--nbn-rule:#22304a;--nbn-hi:#ff4d5e;--nbn-hov:#16233a}}" +
    ":root[data-theme=dark]{--nbn-bg:#0d1522;--nbn-ink:#e8edf3;--nbn-mut:#8b97a8;--nbn-rule:#22304a;--nbn-hi:#ff4d5e;--nbn-hov:#16233a}" +
    "#nbn{position:fixed;top:0;bottom:0;left:0;width:var(--nbn-w);z-index:80;background:var(--nbn-bg);color:var(--nbn-ink);border-right:1px solid var(--nbn-rule);display:flex;flex-direction:column;font:13px/1.45 'Noto Sans SC',system-ui,-apple-system,'PingFang SC',sans-serif;padding-top:env(safe-area-inset-top,0px)}" +
    "#nbn *{box-sizing:border-box}" +
    "#nbn a,#nbn nav,#nbn div,#nbn span{margin:0;border:0;border-radius:0;background:none;box-shadow:none;position:static;height:auto;min-height:0;width:auto;max-width:none;transform:none}" +
    "#nbn a{color:inherit;text-decoration:none;display:block;padding:0;font:inherit;white-space:normal;letter-spacing:normal}" +
    "#nbn .nbn-brand{display:flex;align-items:center;gap:8px;padding:14px 18px;border-bottom:1px solid var(--nbn-rule);font:400 17px/1 'Bebas Neue',Impact,sans-serif;letter-spacing:.06em}" +
    "#nbn .nbn-brand i{display:block;width:9px;height:20px;background:#c8102e;transform:skewX(-14deg)}" +
    "#nbn .nbn-brand small{font:700 10px/1 'Noto Sans SC',sans-serif;letter-spacing:.12em;color:var(--nbn-mut)}" +
    "#nbn .nbn-scroll{display:block;flex:1;overflow-y:auto;padding:8px 0 16px;overscroll-behavior:contain}" +
    "#nbn .nbn-g{margin-top:12px;padding:0 18px 4px;font:400 13px/1 'Bebas Neue',Impact,sans-serif;letter-spacing:.12em;color:var(--nbn-mut);display:flex;gap:8px;align-items:baseline}" +
    "#nbn .nbn-g span{font:700 10px/1 'Noto Sans SC',sans-serif;letter-spacing:.1em}" +
    "#nbn .nbn-i{display:flex;align-items:center;gap:9px;padding:6px 18px;border-left:3px solid transparent}" +
    "#nbn .nbn-i:hover{background:var(--nbn-hov)}" +
    "#nbn .nbn-i.on{border-left-color:var(--nbn-hi);font-weight:700;background:var(--nbn-hov)}" +
    "#nbn .nbn-dot{flex:none;width:10px;height:14px;border-radius:2px;box-shadow:inset 0 0 0 1px rgba(140,150,165,.45)}" +
    "#nbn .nbn-code{margin-left:auto;font:500 10px/1 'JetBrains Mono',ui-monospace,monospace;color:var(--nbn-mut)}" +
    "#nbn .nbn-toc{margin:2px 0 6px 30px;border-left:1px solid var(--nbn-rule)}" +
    "#nbn .nbn-toc a{display:block;padding:4px 10px 4px 12px;margin-left:-1px;border-left:2px solid transparent;color:var(--nbn-mut);font-size:12px;line-height:1.35}" +
    "#nbn .nbn-toc a b{font:400 12px/1 'Bebas Neue',Impact,sans-serif;letter-spacing:.08em;margin-right:6px;color:var(--nbn-ink)}" +
    "#nbn .nbn-toc a:hover{color:var(--nbn-ink)}" +
    "#nbn .nbn-toc a.on{border-left-color:var(--nbn-hi);color:var(--nbn-ink)}" +
    "#nbn .nbn-toc a.on b{color:var(--nbn-hi)}" +
    "#nbn .nbn-foot{border-top:1px solid var(--nbn-rule);padding:10px 18px;font-size:11px;color:var(--nbn-mut);display:flex;gap:14px}" +
    "#nbn .nbn-foot a:hover{color:var(--nbn-ink)}" +
    "html[lang=en] #nbn .zh,html:not([lang=en]) #nbn .en{display:none}" +
    "#nbn-btn{position:fixed;right:max(12px,env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:79;display:none;align-items:center;gap:6px;padding:9px 14px;border:0;border-radius:99px;background:#c8102e;color:#fff;font:700 13px/1 system-ui,-apple-system,'PingFang SC','Noto Sans SC',sans-serif;box-shadow:0 6px 18px -6px rgba(0,0,0,.5);cursor:pointer}" +
    "#nbn-mask{position:fixed;inset:0;z-index:79;background:rgba(5,10,18,.45);display:none}" +
    "@media (min-width:1180px){body{padding-left:var(--nbn-w)!important}}" +
    "@media (max-width:1179px){#nbn{width:min(300px,86vw);transform:translateX(-102%);transition:transform .22s ease;box-shadow:0 0 40px rgba(0,0,0,.3)}" +
      "html.nbn-open #nbn{transform:none}html.nbn-open #nbn-mask{display:block}#nbn-btn{display:inline-flex}" +
      ".totop{bottom:calc(66px + env(safe-area-inset-bottom,0px))!important}}" +
    "details.nbfold{margin:28px 0 0;border-top:1px solid var(--nbn-rule)}details.nbfold>summary{cursor:pointer;list-style:none;padding:14px 0 4px;font:700 14px/1.4 'Noto Sans SC',system-ui,sans-serif;color:var(--nbn-mut)}details.nbfold>summary::-webkit-details-marker{display:none}details.nbfold>summary::before{content:'＋ ';color:var(--nbn-hi)}details.nbfold[open]>summary::before{content:'－ '}details.nbfold>summary:hover{color:var(--nbn-ink)}" +
    "@media print{#nbn,#nbn-btn,#nbn-mask{display:none!important}body{padding-left:0!important}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function dot(c) { return '<span class="nbn-dot" style="background:linear-gradient(135deg,' + C[c[0]] + ' 50%,' + C[c[1]] + ' 50%)"></span>'; }

  // 本页目录
  function toc() {
    var heads = [];
    document.querySelectorAll("section[id]").forEach(function (s) {
      var h = s.querySelector("h2"); if (h && !s.hidden && s.closest("[hidden]") === null) heads.push({ id: s.id, h: h });
    });
    document.querySelectorAll("h2[id]").forEach(function (h) { heads.push({ id: h.id, h: h }); });
    return heads.map(function (x) {
      var h = x.h.cloneNode(true);
      h.querySelectorAll(".en,[lang=en],[lang=ja],.no").forEach(function (n) { n.remove(); });
      var e = h.querySelector(".e"), tag = "";
      if (e) { tag = e.textContent.trim(); e.remove(); }
      else if (h.firstChild && h.firstChild.nodeType === 3 && /^[A-Z!.\s+&-]{2,24}$/.test(h.firstChild.textContent.trim())) { tag = h.firstChild.textContent.trim(); h.firstChild.remove(); }
      var lid = h.querySelector(".lid"); var code = lid ? lid.textContent.trim() : ""; if (lid) lid.remove();
      var label = h.textContent.replace(/\s+/g, " ").trim();
      if (label.length > 22) label = label.slice(0, 21) + "…";
      return { id: x.id, html: (tag ? "<b>" + esc(tag) + "</b>" : "") + esc(label) + (code ? ' <span style="font-family:JetBrains Mono,monospace;font-size:10px">' + esc(code) + "</span>" : "") };
    });
  }

  var T = toc(), tocHtml = "";
  if (T.length) tocHtml = '<div class="nbn-toc">' + T.map(function (t) { return '<a href="#' + esc(t.id) + '" data-id="' + esc(t.id) + '">' + t.html + "</a>"; }).join("") + "</div>";

  var h = '<a class="nbn-brand" href="' + ROOT + 'index.html"><i></i>NORTH BLUE STUDIO <small>北海工作室</small></a><nav class="nbn-scroll" aria-label="站内导航">';
  h += '<a class="nbn-i' + (atHome ? " on" : "") + '" href="' + ROOT + 'index.html"><span class="zh">首页 · 全部成果</span><span class="en">Home · all outputs</span></a>';
  NAV.forEach(function (g) {
    h += '<div class="nbn-g">' + g.g + '<span class="zh">' + g.zh + "</span></div>";
    g.items.forEach(function (it) {
      var on = isHere(it.p);
      h += '<a class="nbn-i' + (on ? " on" : "") + '" href="' + ROOT + it.p + '"' + (on ? ' aria-current="page"' : "") + ">" + dot(it.c) +
        '<span class="zh">' + esc(it.zh) + '</span><span class="en">' + esc(it.en) + "</span>" + (it.code ? '<span class="nbn-code">' + it.code + "</span>" : "") + "</a>";
      if (on) h += tocHtml;
    });
  });
  h += '</nav><div class="nbn-foot"><a href="' + ROOT + 'about/index.html"><span class="zh">关于与版权</span><span class="en">About</span></a><a href="#top" data-top="1"><span class="zh">回到顶部 ↑</span><span class="en">Top ↑</span></a></div>';

  var aside = document.createElement("aside"); aside.id = "nbn"; aside.innerHTML = h;
  var mask = document.createElement("div"); mask.id = "nbn-mask";
  var btn = document.createElement("button"); btn.id = "nbn-btn"; btn.type = "button";
  btn.innerHTML = '☰ <span class="zh">目录</span><span class="en">Menu</span>';
  btn.setAttribute("aria-controls", "nbn");
  document.body.appendChild(aside); document.body.appendChild(mask); document.body.appendChild(btn);
  // 按钮语言跟随页面
  var bs = document.createElement("style"); bs.textContent = "html[lang=en] #nbn-btn .zh,html:not([lang=en]) #nbn-btn .en{display:none}"; document.head.appendChild(bs);

  var root = document.documentElement;
  function close() { root.classList.remove("nbn-open"); }
  btn.onclick = function () { root.classList.toggle("nbn-open"); var on = aside.querySelector(".nbn-toc a.on,.nbn-i.on"); if (on) on.scrollIntoView({ block: "center" }); };
  mask.onclick = close;
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  aside.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a) return;
    if (a.dataset.top) { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); close(); return; }
    if (a.dataset.id) close();
  });

  // 滚动时高亮本页所在段落
  var links = aside.querySelectorAll(".nbn-toc a");
  if (links.length) {
    var targets = T.map(function (t) { return document.getElementById(t.id); }).filter(Boolean);
    function spy() {
      var y = window.innerHeight * 0.3, cur = null;
      targets.forEach(function (el) { if (el.getBoundingClientRect().top <= y) cur = el.id; });
      links.forEach(function (a) { a.classList.toggle("on", a.dataset.id === cur); });
    }
    var tick = false;
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; spy(); }); } }, { passive: true });
    spy();
  }
})();
