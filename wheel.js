/* 北海工作室：头像分页改成「轮盘」。把 .otabs > .avtabs 的头像按钮排成一圈，
   选中的转到最下方，中间大圆显示选中卡组的放大卡图（按脸裁切，见 aa.js FOCUS）。
   原来的按钮和点击切换逻辑不变，只改排布。箭头、键盘左右、手机左右滑都能转。 */
(function () {
  var css =
    ".whl{--sz:min(460px,calc(100vw - 48px));--av:58px;position:relative;width:var(--sz);height:var(--sz);margin:6px auto 18px;user-select:none;touch-action:pan-y}" +
    ".whl::before{content:'';position:absolute;inset:7%;border-radius:50%;background:radial-gradient(circle,rgba(11,37,69,0) 55%,rgba(11,37,69,.10) 56%,rgba(11,37,69,0) 72%);border:1px dashed rgba(11,37,69,.18)}" +
    ".whl .ring{position:absolute;inset:0;transform:rotate(var(--rot));transition:transform .7s cubic-bezier(.2,.8,.2,1)}" +
    ".whl .ring button{position:absolute!important;left:50%;top:50%;width:var(--av)!important;margin:0;padding:0;border:0;background:none;cursor:pointer;" +
    "transform:translate(-50%,-50%) rotate(var(--a)) translate(calc(var(--sz) * .41)) rotate(calc(-1 * (var(--a) + var(--rot))));transition:transform .7s cubic-bezier(.2,.8,.2,1)}" +
    ".whl .ring button>span:not(.avi){display:none}" +
    ".whl .ring .avi{width:var(--av)!important;height:var(--av)!important;box-shadow:0 6px 14px -6px rgba(0,0,0,.5);transition:transform .3s,border-color .3s,filter .3s;filter:saturate(.75) brightness(.92)}" +
    ".whl .ring button:hover .avi{filter:none;transform:scale(1.08)}" +
    ".whl .ring button.on .avi{filter:none;transform:scale(1.32);border-color:var(--pp,#c8102e)!important;box-shadow:0 0 0 4px rgba(255,255,255,.9),0 10px 22px -6px rgba(0,0,0,.6)}" +
    ".whl .hub{position:absolute;left:50%;top:47%;width:52%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden;" +
    "box-shadow:0 0 0 6px #fff,0 0 0 8px var(--pp,#c8102e),0 22px 40px -18px rgba(0,0,0,.7);background:#0d1828}" +
    ".whl .hub img{transition:scale .7s ease,opacity .25s}.whl .hub.sw img{opacity:.2;scale:1.12}" +
    ".whl .hub::after{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(8,14,24,.92) 0%,rgba(8,14,24,.35) 32%,rgba(8,14,24,0) 55%),radial-gradient(circle,rgba(0,0,0,0) 60%,rgba(0,0,0,.35) 100%)}" +
    ".whl .hub b{position:absolute;z-index:2;left:8%;right:8%;bottom:13%;text-align:center;color:#fff;font:900 clamp(15px,4.4vw,21px)/1.25 'Noto Sans SC',system-ui,sans-serif;text-shadow:0 2px 8px rgba(0,0,0,.7)}" +
    ".whl .hub i{position:absolute;z-index:2;left:0;right:0;bottom:7%;text-align:center;color:rgba(255,255,255,.7);font:normal 10px 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em}" +
    ".whl .nav{position:absolute;bottom:2%;width:40px;height:40px;border-radius:50%;border:1px solid rgba(11,37,69,.25);background:#fff;color:#0b2545;font:700 20px/1 system-ui;cursor:pointer;display:grid;place-items:center;box-shadow:0 4px 12px -6px rgba(0,0,0,.4)}" +
    ".whl .nav:hover{background:#0b2545;color:#fff}.whl .prev{left:2%}.whl .next{right:2%}" +
    "@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .whl .hub{box-shadow:0 0 0 6px #0a111c,0 0 0 8px var(--pp,#ff4d5e),0 22px 40px -18px rgba(0,0,0,.7)}:root:not([data-theme=light]) .whl .nav{background:#111c2d;color:#e8edf3}:root:not([data-theme=light]) .whl::before{border-color:rgba(156,195,238,.2)}}" +
    "@media (max-width:560px){.whl{--av:44px}}" +
    "@media (prefers-reduced-motion:reduce){.whl .ring,.whl .ring button,.whl .hub img{transition:none}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function build(tabs) {
    var btns = [].slice.call(tabs.querySelectorAll(":scope > button"));
    var n = btns.length; if (n < 3) return;
    var whl = document.createElement("div"); whl.className = "whl";
    var ring = document.createElement("div"); ring.className = "ring";
    var hub = document.createElement("div"); hub.className = "hub";
    var himg = document.createElement("img"); himg.alt = ""; hub.setAttribute("data-crop", "175"); hub.setAttribute("data-cy", "40");
    var hb = document.createElement("b"), hi = document.createElement("i");
    hub.append(himg, hb, hi);
    var prev = document.createElement("button"), next = document.createElement("button");
    prev.type = next.type = "button"; prev.className = "nav prev"; next.className = "nav next";
    prev.textContent = "‹"; next.textContent = "›"; prev.setAttribute("aria-label", "上一个"); next.setAttribute("aria-label", "下一个");
    btns.forEach(function (b, k) { b.style.setProperty("--a", (k * 360 / n) + "deg"); ring.appendChild(b); });
    whl.append(ring, hub, prev, next);
    tabs.appendChild(whl);
    tabs.style.overflow = "visible"; tabs.style.display = "block";
    var cur = -1, turns = 0;
    function sel(k, fromClick) {
      k = (k + n) % n;
      var step = k * 360 / n, want = 90 - step;               // 选中的转到正下方
      var rot = want + 360 * turns, prevRot = parseFloat(whl.style.getPropertyValue("--rot")) || rot;
      while (rot - prevRot > 180) { rot -= 360; turns--; }   // 走最短的方向
      while (prevRot - rot > 180) { rot += 360; turns++; }
      whl.style.setProperty("--rot", rot + "deg");
      var b = btns[k], im = b.querySelector("img"), lab = b.querySelector("span:not(.avi)");
      hub.classList.add("sw");
      setTimeout(function () {
        if (im) { himg.style.display = ""; himg.removeAttribute("data-aa"); himg.src = im.getAttribute("src"); if (window.NBcrop) window.NBcrop(himg); }
        else himg.style.display = "none";
        hb.textContent = lab ? lab.textContent : "";
        var m = (im && im.getAttribute("src") || "").match(/([A-Z]{1,5}\d{0,2}-\d{3})/); hi.textContent = m ? m[1] : "";
        hub.classList.remove("sw");
      }, cur < 0 ? 0 : 180);
      cur = k;
      if (!fromClick) b.click();
    }
    btns.forEach(function (b, k) { b.addEventListener("click", function () { if (k !== cur) sel(k, true); }); });
    prev.onclick = function () { sel(cur - 1); }; next.onclick = function () { sel(cur + 1); };
    whl.tabIndex = 0;
    whl.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") { sel(cur - 1); e.preventDefault(); } if (e.key === "ArrowRight") { sel(cur + 1); e.preventDefault(); } });
    var x0 = null;
    whl.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    whl.addEventListener("touchend", function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 40) sel(cur + (dx < 0 ? 1 : -1)); }, { passive: true });
    var on = btns.findIndex(function (b) { return b.classList.contains("on") || b.getAttribute("aria-selected") === "true"; });
    sel(on < 0 ? 0 : on, true);
  }
  function init() { document.querySelectorAll(".otabs > .avtabs").forEach(build); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
