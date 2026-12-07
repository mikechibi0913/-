const { chromium } = require('playwright');
const fs=require('fs');
const hooks={A:'「おい、日本人!! 何してる!?」',B:'「タダでやっちゃダメだって!!」',C:'「なぜ運転手の魚にだけ…!?」'};
const img='data:image/png;base64,'+fs.readFileSync('src.png').toString('base64');
const f1='data:font/woff2;base64,'+fs.readFileSync('fonts/noto-sans-jp-japanese-900-normal.woff2').toString('base64');
const html=h=>`<html><head><style>
@font-face{font-family:N;src:url(${f1});font-weight:900}
*{margin:0;padding:0}body{width:1280px;height:720px;overflow:hidden;font-family:N;font-weight:900;position:relative}
.bg{position:absolute;left:-5px;top:0;width:1290px;height:720px;background:url(${img}) center/cover;filter:saturate(1.25) contrast(1.08) brightness(1.05)}
.t{position:absolute;white-space:nowrap;paint-order:stroke fill;line-height:1}
.hook{top:10px;left:0;width:1280px;text-align:center;font-size:92px;color:#ffe600;-webkit-text-stroke:18px #000;letter-spacing:-2px;text-shadow:0 6px 0 #000}
.shade{position:absolute;left:0;right:0;top:0;height:140px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,0))}
.l1{left:0;width:1280px;text-align:left;padding-left:18px;bottom:116px;font-size:64px;color:#33e1ff;-webkit-text-stroke:14px #062a63}
.band{position:absolute;left:0;right:0;bottom:0;height:118px;background:linear-gradient(#0b2f7a,#061a48)}
.l2{left:0;width:1280px;text-align:center;bottom:12px;font-size:72px;color:#ff1a1a;-webkit-text-stroke:15px #fff;letter-spacing:-3px}
.burst{position:absolute;left:300px;top:160px;width:120px;height:120px;background:#fff;clip-path:polygon(50% 0,61% 30%,95% 20%,72% 47%,100% 70%,66% 70%,60% 100%,45% 74%,15% 95%,28% 64%,0 45%,32% 38%,18% 8%,45% 28%);display:flex;align-items:center;justify-content:center;font-size:54px;color:#e00}
.anger{left:120px;top:150px;font-size:64px;color:#e00;-webkit-text-stroke:8px #fff}
.say{left:840px;top:205px;font-size:40px;color:#111;-webkit-text-stroke:9px #fff;transform:rotate(-6deg)}
.lines{left:905px;top:150px;font-size:46px;color:#111;-webkit-text-stroke:6px #ffe600;transform:rotate(-20deg)}
</style></head><body><div class=bg></div><div class=shade></div>
<div class="t hook">${h}</div>
<div class=burst>!!</div><div class="t anger">💢</div>

<div class="t say">悪いことはしません！</div>
<svg style="position:absolute;left:1100px;top:270px" width="170" height="170" viewBox="0 0 170 170"><g transform="rotate(225 85 85)"><polygon points="85,5 150,75 110,75 110,165 60,165 60,75 20,75" fill="#ff1a1a" stroke="#fff" stroke-width="9" stroke-linejoin="round" paint-order="stroke"/></g></svg>
<div class=band></div>
<div class="t l1">アメリカの廃業寸前スーパーで</div>
<div class="t l2">日本人バイトが“ひと手間”を始めた結果</div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const k of Object.keys(hooks)){await p.setContent(html(hooks[k]));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`thumb_${k}.png`});}
await b.close();})();
