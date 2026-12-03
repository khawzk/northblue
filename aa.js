/* 北海工作室：卡图一律换成异画（AA）版。异画图取自官方卡表网站，存在本站 aa/ 文件夹（400px JPG）；加载失败时退回原版卡图。
   有多个异画版本时取最新的一版（编号最大）。没有异画的卡保持原版。 */
(function(){
  var AA = "OP05-098_p1 OP06-115_p1 OP09-081_p1 OP09-086_p1 OP17-062_p1 EB01-012_p2 EB01-061_p1 EB02-001_p1 EB02-017_p1 EB02-022_p1 EB02-035_p2 EB02-061_p3 EB03-024_p2 EB03-055_p2 EB04-002_p1 EB04-007_p2 EB04-018_p1 EB04-031_p1 EB04-038_p1 EB04-058_p1 EB05-001_p1 EB05-004_p1 EB05-006_p2 EB05-010_p2 EB05-016_p2 EB05-018_p1 EB05-021_p1 EB05-028_p1 EB05-037_p1 EB05-046_p1 EB05-050_p2 EB05-052_p1 EB05-055_p3 EB05-057_p1 EB05-061_p1 OP01-003_p1 OP01-016_p9 OP01-029_p1 OP01-055_p2 OP01-094_p1 OP04-016_p3 OP05-002_p2 OP05-004_p2 OP05-005_p1 OP05-011_p1 OP05-015_p4 OP05-067_p4 OP05-077_p1 OP05-082_p3 OP05-119_p8 OP06-016_p1 OP06-058_p1 OP07-005_p1 OP07-015_p3 OP07-022_p1 OP07-036_p1 OP07-056_p1 OP07-076_p1 OP08-036_p1 OP08-067_p2 OP09-004_p7 OP09-009_p2 OP09-042_p3 OP09-048_p1 OP09-051_p6 OP09-056_p1 OP09-057_p2 OP09-069_p2 OP09-072_p1 OP09-077_p2 OP09-078_p2 OP09-118_p3 OP10-003_p1 OP10-018_p1 OP10-065_p1 OP10-067_p1 OP10-072_p1 OP12-015_p1 OP12-037_p1 OP12-061_p1 OP12-063_p3 OP12-071_p1 OP12-108_p1 OP12-112_p2 OP13-001_p2 OP13-004_p2 OP13-007_p1 OP13-012_p2 OP13-016_p1 OP13-027_p1 OP13-031_p1 OP13-040_p1 OP13-076_p1 OP13-079_p1 OP13-080_p2 OP13-082_p1 OP13-083_p2 OP13-084_p2 OP13-086_p1 OP13-089_p2 OP13-091_p2 OP13-113_p2 OP13-118_p5 OP14-001_p1 OP14-004_p1 OP14-009_p1 OP14-013_p1 OP14-015_p1 OP14-031_p1 OP14-096_p1 OP14-108_p1 OP14-118_p2 OP15-032_p1 OP15-058_p1 OP15-060_p2 OP15-061_p1 OP15-074_p1 OP15-077_p1 OP15-078_p1 OP15-118_p2 OP16-022_p1 OP16-026_p1 OP16-032_p2 OP16-034_p2 OP16-042_p1 OP16-045_p1 OP16-048_p1 OP16-055_p1 OP16-056_p1 OP16-065_p2 OP16-079_p1 OP16-082_p1 OP16-085_p1 OP16-092_p2 OP16-097_p1 OP16-098_p2 OP16-119_p1 OP17-005_p2 OP17-020_p1 OP17-022_p2 OP17-027_p2 OP17-031_p1 OP17-033_p1 OP17-037_p1 OP17-039_p1 OP17-040_p1 OP17-044_p1 OP17-045_p1 OP17-046_p1 OP17-048_p1 OP17-049_p1 OP17-054_p2 OP17-058_p1 OP17-061_p1 OP17-080_p1 OP17-081_p1 OP17-087_p1 OP17-093_p1 OP17-109_p1 OP17-112_p2 OP17-114_p1 OP17-118_p2 OP17-119_p3 OP18-001_p1 OP18-004_p1 OP18-011_p1 OP18-021_p1 OP18-022_p1 OP18-031_p2 OP18-034_p1 OP18-041_p1 OP18-046_p1 OP18-048_p1 OP18-051_p1 OP18-060_p2 OP18-061_p1 OP18-064_p1 OP18-065_p2 OP18-079_p1 OP18-083_p1 OP18-084_p2 OP18-088_p1 OP18-093_p2 OP18-096_p1 OP18-099_p1 OP18-100_p1 OP18-113_p1 OP18-118_p1 OP18-119_p2 P-084_p1 P-088_p1 P-093_p1 P-107_p1 PRB02-003_p1 PRB02-005_p1 ST10-010_p3 ST18-001_p3 ST18-004_p2 ST21-003_p2 ST21-014_p1 ST21-017_p1 ST30-001_p1 ST30-004_p1 ST30-012_p2 ST30-014_p1 ST31-004_p1 ST32-001_p1 ST32-002_p1 ST34-004_p1 OP09-097_p1 OP07-085_p2 OP17-107_p1 OP16-116_p1";
  var BASE = (document.currentScript && document.currentScript.src || "").replace(/aa\.js(\?.*)?$/, "") + "aa/";
  var map = {};
  AA.split(" ").forEach(function(s){ map[s.split("_")[0]] = s; });
  var RE = /(?:^|\/)((?:[A-Z]{1,5}\d{0,2})-\d{3})\.jpg(?:$|\?)/;
  function swap(img){
    if (img.dataset.aa) return;
    var src = img.getAttribute("src") || "";
    var m = src.match(RE);
    if (!m || !map[m[1]]) return;
    if (NOAA[m[1]] && img.parentElement && img.parentElement.matches(".avi,.thumb,.lthumb,[data-crop]")) {
      img.dataset.aa = "base";                         // 头像用官方原画（异画里看不到脸）
      img.onerror = function(){ img.onerror = null; img.src = src; };
      img.src = "https://wsrv.nl/?url=asia-en.onepiece-cardgame.com/images/cardlist/card/" + m[1] + ".png&w=480&output=jpg";
      return;
    }
    img.dataset.aa = map[m[1]];
    img.onerror = function(){ img.onerror = null; img.src = src; };   // 异画图打不开就退回原版
    img.src = BASE + map[m[1]] + ".jpg";
  }

  /* 头像/横幅裁切：按角色脸的位置裁（fx, fy = 脸在卡图上的位置，百分比，按实际显示的异画版）。
     容器：.avi .thumb .lthumb（正方形）或 [data-crop]（data-crop=放大倍数%，data-ar=容器宽高比）。 */
  // [x%, y%, 头像放大倍数]：脸中心在卡图上的位置（12/03 按网格逐张量过）。FOCUS 是异画，BASEF 是官方原画。
  var FOCUS = {"EB05-010":[66,38,150],"OP01-003":[47,37,200],"OP05-002":[57,30,280],"OP05-077":[61,25,350],"OP09-042":[57,11,380],"OP09-081":[50,28,180],"OP10-003":[35,36,260],"OP12-061":[62,26,300],"OP13-001":[47,36,180],"OP13-004":[37,26,300],"OP13-079":[36,35,200],"OP14-001":[44,38,260],"OP15-058":[52,24,300],"OP15-074":[27,19,260],"OP16-022":[45,16,340],"OP16-079":[34,17,320],"OP17-020":[62,34,190],"OP17-039":[50,35,170],"OP17-058":[48,30,230],"OP18-001":[16,23,330],"OP18-022":[33,26,260],"OP18-041":[46,34,380],"OP18-060":[29,38,300],"OP18-064":[25,18,260],"OP18-079":[32,21,260],"ST07-001":[42,35],"ST10-002":[45,25],"ST10-010":[62,27,300],"ST30-001":[14,17,360]};
  var BASEF = {"OP18-060":[33,39],"OP17-039":[56,15],"OP09-042":[57,32,220],"OP18-021":[56,15,260],"ST10-002":[48,19],"OP18-079":[30,22],"OP15-058":[48,15],"OP14-001":[30,29],"OP13-001":[37,33],"EB05-010":[45,17],"OP18-041":[38,24],"OP18-022":[52,31],"OP13-004":[26,28],"ST30-001":[20,18],"OP18-001":[21,23],"OP09-081":[50,26],"OP17-058":[48,32]};
  // 异画里看不到脸的，头像改用原画
  var NOAA = {"OP18-021":1,"OP09-042":1};
  var RE2 = /((?:[A-Z]{1,5}\d{0,2})-\d{3})(?:_p\d+)?\.(?:jpg|png)/;
  function crop(img){
    var box = img.parentElement; if (!box || !box.matches(".avi,.thumb,.lthumb,[data-crop]")) return;
    var m = (img.getAttribute("src") || "").match(RE2), fa = box.getAttribute("data-f");
    var isAA = /\/aa\//.test(img.getAttribute("src") || "");
    var f = fa ? fa.split(",").map(Number) : ((m && (isAA ? FOCUS : BASEF)[m[1]]) || [50, 25]);
    var z = parseFloat(box.getAttribute("data-crop")) || f[2] || 300, ar = parseFloat(box.getAttribute("data-ar")) || 1;
    var cy = parseFloat(box.getAttribute("data-cy")) || 50, K = 88 / 63 * ar;
    var cap = parseFloat(box.getAttribute("data-max")) || 340;
    // 自动加大放大倍数，保证脸点正好落在 (50%, cy)，不会被卡边夹住
    var zx = 5000 / Math.max(1, Math.min(f[0], 100 - f[0]));
    var zy = Math.max(100 * cy / Math.max(1, f[1]), 100 * (100 - cy) / Math.max(1, 100 - f[1])) / K;
    z = Math.min(cap, Math.max(z, zx, zy));
    // 官方原图有 SAMPLE 水印（约卡高 44% 起）：放得下就让窗口底边停在水印上方
    if (!isAA && f[1] < 40) {
      var zb = (100 - cy) / (0.44 - f[1] / 100) / K;
      if (zb <= cap) z = Math.max(z, zb);
    }
    // 右上角的战力数字（卡高 8% 以上、卡宽 65% 以右）：放得下就避开
    var cand = [];
    if (f[1] > 8) cand.push(100 * cy / (f[1] - 8) / K);
    if (f[0] < 65) cand.push(5000 / (65 - f[0]));
    var zp = Math.min.apply(null, cand.concat([1e9]));
    if (zp <= cap && box.hasAttribute("data-max")) z = Math.max(z, zp);
    var ih = z * K;                                  // 图高，按容器高的百分比
    var L = Math.min(0, Math.max(100 - z, 50 - f[0] / 100 * z));
    var T = Math.min(0, Math.max(100 - ih, cy - f[1] / 100 * ih));
    if (getComputedStyle(box).position === "static") box.style.position = "relative";
    box.style.overflow = "hidden";
    img.style.cssText += ";position:absolute;max-width:none;height:auto;width:" + z + "%;left:" + L + "%;top:" + T + "%;transform:none;object-fit:fill";
  }
  window.NBcrop = crop;
  function scan(root){
    if (root.tagName === "IMG") { swap(root); crop(root); }
    if (root.querySelectorAll) root.querySelectorAll("img").forEach(function(i){ swap(i); crop(i); });
  }
  new MutationObserver(function(ms){
    ms.forEach(function(m){
      if (m.type === "attributes") { if (m.target.tagName === "IMG" && !m.target.dataset.aa) swap(m.target); return; }
      m.addedNodes.forEach(function(n){ if (n.nodeType === 1) scan(n); });
    });
  }).observe(document.documentElement, {childList:true, subtree:true, attributes:true, attributeFilter:["src"]});
  if (document.body) scan(document.body);
})();
