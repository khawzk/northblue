/* 北海工作室：牌表旁边加「做 WTB 收卡图」按钮，带着这份牌表打开 tools/wtb。 */
(function(){
  var me = document.currentScript, tool = new URL("tools/wtb/index.html", me ? me.src : location.href).href;
  var LINE = /^\s*\d+x(?:OP|EB|ST|PRB|P)\d{0,2}-\d{3}\s*$/i;
  function run(){
    document.querySelectorAll("pre, code").forEach(function(el){
      var lines = el.textContent.trim().split(/\n/);
      if (lines.length < 8 || !lines.every(function(l){ return LINE.test(l); })) return;
      var href = tool + "#list=" + encodeURIComponent(lines.map(function(l){ return l.trim(); }).join(","));
      var a = document.createElement("a"); a.href = href; a.target = "_blank"; a.rel = "noopener";
      var prev = el.previousElementSibling, box = el.closest(".listbar");
      if (prev && prev.classList.contains("copy")) { // lists page: pill next to the Copy button
        // not class "copy": the page's copy handler reads the next sibling of each .copy button
        a.style.cssText = "display:inline-block;margin:6px 6px 0 0;font:600 .78rem var(--body);border:1px solid var(--accent);background:var(--panel);color:var(--accent);border-radius:999px;padding:3px 12px;text-decoration:none";
        a.innerHTML = '<span class="t" lang="zh">做 WTB 收卡图</span><span class="t" lang="en">Make WTB image</span><span class="t" lang="ja">WTB画像を作る</span>';
        prev.before(a);
      } else if (box && box.querySelector(".btns")) { // guide pages
        a.className = "btn"; a.style.textDecoration = "none";
        a.innerHTML = '<span class="zh">做 WTB 收卡图</span><span class="en">Make WTB image</span>';
        box.querySelector(".btns").append(a);
      } else {
        a.className = "btn"; a.textContent = "WTB image →"; a.style.display = "inline-block"; a.style.marginTop = "6px";
        el.after(a);
      }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
