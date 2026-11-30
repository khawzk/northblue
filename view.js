/* 北海工作室：手机上卡图默认用 3 列网格，卡效文字折叠（点「卡效」展开）；右下角按钮可切回列表（大图）。选择会记在你的浏览器里。
   用法：<script src="view.js" data-card=".card" data-text=".role"></script> 放在 body 末尾。 */
(function(){
  var s = document.currentScript, CARD = s.dataset.card, TEXT = s.dataset.text, KEY = "nbs-view";
  var root = document.documentElement, mq = window.matchMedia("(max-width:700px)");
  var st = document.createElement("style");
  st.textContent =
    ".nbs-more{display:none}" +
    "@media (max-width:700px){" +
      "html:not(.nbs-list) [data-nbs-text]{display:none!important}" +
      "html:not(.nbs-list) .nbs-open [data-nbs-text]{display:block!important}" +
      "html:not(.nbs-list) .nbs-more{display:inline-flex;align-items:center;gap:3px;align-self:flex-start;font:700 11px/1 system-ui,-apple-system,'PingFang SC','Noto Sans SC',sans-serif;padding:4px 8px;margin:2px 0;border:1px solid currentColor;border-radius:99px;background:transparent;color:inherit;opacity:.75;cursor:pointer}" +
      ".nbs-open .nbs-more{opacity:1}" +
      ".nbs-viewbtn{position:fixed;left:max(12px,env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:50;display:inline-flex;align-items:center;gap:6px;padding:8px 12px;opacity:.92;border-radius:99px;border:0;background:#0b2545;color:#fff;font:700 13px/1 system-ui,-apple-system,'PingFang SC','Noto Sans SC',sans-serif;box-shadow:0 6px 18px -6px rgba(0,0,0,.5);cursor:pointer}" +
    "}" +
    "@media (min-width:701px){.nbs-viewbtn{display:none}}";
  document.head.appendChild(st);
  var mode = "grid";
  try { mode = localStorage.getItem(KEY) || "grid"; } catch (e) {}
  function apply(){
    root.classList.toggle("nbs-list", mode === "list");
    btn.textContent = mode === "list" ? "▦ 一行 3 张" : "☰ 列表看大图";
  }
  var btn = document.createElement("button");
  btn.type = "button"; btn.className = "nbs-viewbtn";
  btn.onclick = function(){
    mode = mode === "list" ? "grid" : "list";
    try { localStorage.setItem(KEY, mode); } catch (e) {}
    apply();
  };
  document.body.appendChild(btn);
  apply();
  document.querySelectorAll(CARD).forEach(function(card){
    var t = card.querySelector(TEXT);
    if (!t) return;
    t.setAttribute("data-nbs-text", "");
    var b = document.createElement("button");
    b.type = "button"; b.className = "nbs-more"; b.textContent = "卡效 ▾";
    b.onclick = function(e){
      e.preventDefault(); e.stopPropagation();
      var open = card.classList.toggle("nbs-open");
      b.textContent = open ? "卡效 ▴" : "卡效 ▾";
    };
    t.parentNode.insertBefore(b, t);
  });
})();
