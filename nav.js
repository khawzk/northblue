/* 北海工作室：本页小目录。只列本页的段落（section[id] > h2、h2[id]），不放全站菜单。
   电脑宽屏（≥1420px）：滚过开头后，左侧空白处出现一列细小的段落名，滚到哪段就高亮哪段。
   较窄屏幕和手机：滚过开头后右下角出现小「目录」按钮，点开是本页段落的小清单。
   每页在 </body> 前加 <script src="（相对根目录）nav.js?v=2"></script>。段落少于 3 个的页面不显示。 */
(function () {
  var V = ":root{--nbt-ink:#0b1220;--nbt-mut:#8a94a3;--nbt-hi:#c8102e;--nbt-bg:#fff;--nbt-rule:#e3e6ea}" +
    "@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--nbt-ink:#e8edf3;--nbt-mut:#7d8898;--nbt-hi:#ff4d5e;--nbt-bg:#101b2c;--nbt-rule:#233149}}" +
    ":root[data-theme=dark]{--nbt-ink:#e8edf3;--nbt-mut:#7d8898;--nbt-hi:#ff4d5e;--nbt-bg:#101b2c;--nbt-rule:#233149}" +
    // 折叠的其他牌表（details.nbfold）
    "details.nbfold{margin:28px 0 0;border-top:1px solid var(--nbt-rule)}details.nbfold>summary{cursor:pointer;list-style:none;padding:14px 0 4px;font:700 14px/1.4 'Noto Sans SC',system-ui,sans-serif;color:var(--nbt-mut)}details.nbfold>summary::-webkit-details-marker{display:none}details.nbfold>summary::before{content:'＋ ';color:var(--nbt-hi)}details.nbfold[open]>summary::before{content:'－ '}details.nbfold>summary:hover{color:var(--nbt-ink)}";
  var s0 = document.createElement("style"); s0.textContent = V; document.head.appendChild(s0);

  if (document.body && document.body.hasAttribute("data-notoc")) return; // 首页不要侧边目录（Mark 12/03）
  if (/\/lists\//.test(location.pathname)) return; // 牌表页已有自己的卡组导航条
  var heads = [];
  document.querySelectorAll("section[id]").forEach(function (s) {
    var h = s.querySelector("h2"); if (h && !s.closest("[hidden]")) heads.push({ id: s.id, h: h });
  });
  document.querySelectorAll("h2[id]").forEach(function (h) { heads.push({ id: h.id, h: h }); });
  if (heads.length < 3) return;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var T = heads.map(function (x) {
    var h = x.h.cloneNode(true);
    h.querySelectorAll(".en,[lang=en],[lang=ja],.no,small").forEach(function (n) { n.remove(); });
    var e = h.querySelector(".e"), tag = "";
    if (e) { tag = e.textContent.trim(); e.remove(); }
    else if (h.firstChild && h.firstChild.nodeType === 3 && /^[A-Z!.\s+&-]{2,24}$/.test(h.firstChild.textContent.trim())) { tag = h.firstChild.textContent.trim(); h.firstChild.remove(); }
    var zh = h.textContent.replace(/\s+/g, " ").trim().split(/[：:（(，,]/)[0];
    if (zh.length > 9) zh = zh.slice(0, 8) + "…";
    return { id: x.id, tag: tag, zh: zh };
  });

  var css =
    "#nbt{position:fixed;z-index:70;font:12px/1.3 'Noto Sans SC',system-ui,-apple-system,'PingFang SC',sans-serif}" +
    "#nbt a{display:flex;align-items:baseline;gap:6px;color:var(--nbt-mut);text-decoration:none;padding:4px 0 4px 10px;border:0;border-left:2px solid var(--nbt-rule);margin:0;background:none;border-radius:0;white-space:nowrap}" +
    "#nbt a b{font:400 13px/1 'Bebas Neue',Impact,sans-serif;letter-spacing:.08em;color:inherit}" +
    "#nbt a span{font-size:11px}" +
    "#nbt a:hover{color:var(--nbt-ink)}" +
    "#nbt a.on{color:var(--nbt-hi);border-left-color:var(--nbt-hi)}" +
    "html[lang=en] #nbt a b+span{display:none}" +
    "#nbt-btn{display:none}" +
    "@media (min-width:1420px){#nbt{left:18px;top:50%;transform:translateY(-50%);max-height:80vh;overflow:auto;opacity:0;pointer-events:none;transition:opacity .25s}" +
      "html.nbt-show #nbt{opacity:1;pointer-events:auto}}" +
    "@media (max-width:1419px){#nbt{right:max(12px,env(safe-area-inset-right,0px));bottom:calc(56px + env(safe-area-inset-bottom,0px));background:var(--nbt-bg);border:1px solid var(--nbt-rule);border-radius:10px;padding:8px 14px 8px 6px;box-shadow:0 10px 30px -10px rgba(0,0,0,.35);max-height:60vh;overflow:auto;display:none}" +
      "html.nbt-open #nbt{display:block}" +
      "#nbt a{padding:7px 0 7px 10px}" +
      "#nbt-btn{position:fixed;z-index:70;right:max(12px,env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));display:inline-flex;align-items:center;gap:5px;padding:7px 12px;border:1px solid var(--nbt-rule);border-radius:99px;background:var(--nbt-bg);color:var(--nbt-ink);font:700 12px/1 system-ui,-apple-system,'PingFang SC','Noto Sans SC',sans-serif;box-shadow:0 4px 14px -6px rgba(0,0,0,.35);cursor:pointer;opacity:.92}" +
      "html:not(.nbt-show) #nbt-btn{display:none}}" +
    "@media print{#nbt,#nbt-btn{display:none!important}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var box = document.createElement("nav"); box.id = "nbt"; box.setAttribute("aria-label", "本页目录");
  box.innerHTML = T.map(function (t) {
    return '<a href="#' + esc(t.id) + '" data-id="' + esc(t.id) + '">' + (t.tag ? "<b>" + esc(t.tag) + "</b>" : "") + (t.zh ? "<span>" + esc(t.zh) + "</span>" : "") + "</a>";
  }).join("");
  var btn = document.createElement("button"); btn.id = "nbt-btn"; btn.type = "button"; btn.textContent = "☰ 目录";
  document.body.appendChild(box); document.body.appendChild(btn);

  var root = document.documentElement;
  btn.onclick = function (e) { e.stopPropagation(); root.classList.toggle("nbt-open"); };
  document.addEventListener("click", function (e) { if (!e.target.closest("#nbt-btn") && (!e.target.closest("#nbt") || e.target.closest("a"))) root.classList.remove("nbt-open"); });

  var links = box.querySelectorAll("a");
  var targets = T.map(function (t) { return document.getElementById(t.id); });
  function spy() {
    root.classList.toggle("nbt-show", scrollY > innerHeight * 0.5);
    var y = innerHeight * 0.3, cur = null;
    targets.forEach(function (el) { if (el && el.getBoundingClientRect().top <= y) cur = el.id; });
    links.forEach(function (a) { a.classList.toggle("on", a.dataset.id === cur); });
  }
  var tick = false;
  addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; spy(); }); } }, { passive: true });
  spy();
})();
