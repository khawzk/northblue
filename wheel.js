/* 北海工作室：头像分页改成「轮盘」。把 .otabs > .avtabs 的头像按钮排成一圈，
   选中的转到最下方，中间大圆显示选中卡组的放大卡图（按脸裁切，见 aa.js FOCUS）。
   原来的按钮和点击切换逻辑不变，只改排布。箭头、键盘左右、手机左右滑都能转。 */
(function () {
  var css =
    ".whlw{display:flex;align-items:center;gap:20px;margin:4px 0 14px}" +
    ".whl{--sz:176px;--av:32px;position:relative;flex:none;width:var(--sz);height:var(--sz);user-select:none;touch-action:pan-y;outline:none}" +
    ".whl::before{content:'';position:absolute;inset:9%;border-radius:50%;border:1px solid var(--rule,#dfe3e8)}" +
    ".whl .ring{position:absolute;inset:0;transform:rotate(var(--rot));transition:transform .6s cubic-bezier(.2,.8,.2,1)}" +
    ".whl .ring button{position:absolute!important;left:50%;top:50%;width:var(--av)!important;margin:0;padding:0;border:0;background:none;cursor:pointer;" +
    "transform:translate(-50%,-50%) rotate(var(--a)) translate(calc(var(--sz) * .41)) rotate(calc(-1 * (var(--a) + var(--rot))));transition:transform .6s cubic-bezier(.2,.8,.2,1)}" +
    ".whl .ring button>span:not(.avi){display:none}" +
    ".whl .ring .avi{width:var(--av)!important;height:var(--av)!important;border-width:1.5px!important;font-size:12px!important;box-shadow:none;transition:transform .25s,border-color .25s,opacity .25s;opacity:.7}" +
    ".whl .ring button:hover .avi{opacity:1}" +
    ".whl .ring button.on .avi{opacity:1;transform:scale(1.15);border-color:var(--pp,#c8102e)!important}" +
    ".whl .hub{position:absolute;left:50%;top:50%;width:44%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden;border:1.5px solid var(--pp,#c8102e);background:var(--sea,#f3f5f8)}" +
    ".whl .hub img{transition:opacity .2s}.whl .hub.sw img{opacity:.3}" +
    ".whli{min-width:0}" +
    ".whli i{display:block;font:normal 11px 'JetBrains Mono',ui-monospace,monospace;color:var(--muted,#5d6977);letter-spacing:.08em}" +
    ".whli b{display:block;font-size:18px;font-weight:900;line-height:1.3;margin:2px 0 8px}" +
    ".whli span{display:flex;align-items:center;gap:6px;font:11px 'JetBrains Mono',ui-monospace,monospace;color:var(--muted,#5d6977)}" +
    ".whli button{width:28px;height:28px;border-radius:50%;border:1px solid var(--rule,#dfe3e8);background:transparent;color:inherit;font:700 15px/1 system-ui;cursor:pointer;display:grid;place-items:center;color:var(--ink,#0f1720)}" +
    ".whli button:hover{border-color:currentColor}" +
    "@media (max-width:560px){.whl{--sz:150px;--av:28px}.whlw{gap:14px}.whli b{font-size:16px}}" +
    "@media (prefers-reduced-motion:reduce){.whl .ring,.whl .ring button{transition:none}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function build(tabs) {
    var btns = [].slice.call(tabs.querySelectorAll(":scope > button"));
    btns.forEach(function (b) { var i = b.querySelector("img"); if (i) i.loading = "eager"; });
    var n = btns.length; if (n < 3) return;
    var whl = document.createElement("div"); whl.className = "whl";
    var ring = document.createElement("div"); ring.className = "ring";
    var hub = document.createElement("div"); hub.className = "hub";
    var himg = document.createElement("img"); himg.alt = ""; hub.setAttribute("data-crop", ""); hub.setAttribute("data-cy", "50");
    var hb = document.createElement("b"), hi = document.createElement("i");
    hub.append(himg);
    var wrap = document.createElement("div"); wrap.className = "whlw";
    var info = document.createElement("div"); info.className = "whli";
    var ctr = document.createElement("span"), pos = document.createElement("em"); pos.style.fontStyle = "normal";
    var prev = document.createElement("button"), next = document.createElement("button");
    prev.type = next.type = "button"; 
    prev.textContent = "‹"; next.textContent = "›"; prev.setAttribute("aria-label", "上一个"); next.setAttribute("aria-label", "下一个");
    btns.forEach(function (b, k) { b.style.setProperty("--a", (k * 360 / n) + "deg"); ring.appendChild(b); });
    whl.append(ring, hub);
    ctr.append(prev, pos, next); info.append(hi, hb, ctr);
    wrap.append(whl, info);
    tabs.appendChild(wrap);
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
      }, cur < 0 ? 0 : 120);
      cur = k; pos.textContent = (k + 1) + " / " + n;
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
