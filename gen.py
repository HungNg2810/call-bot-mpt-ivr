import html
def esc(s): return html.escape(s, quote=False)
out=[]
MARK='arT'
def gopen(i): return f'<g data-n="{i}">' if i else '<g>'
def text(cx,cy,lines,cls='lbl',sub=None):
    n=len(lines); lh=16
    y0=cy-(n-1)*lh/2+4
    for i,(t,c) in enumerate(lines):
        out.append(f'<text x="{cx}" y="{y0+i*lh:.1f}" class="{c}" text-anchor="middle">{esc(t)}</text>')
def rect(cx,cy,w,h,lines,cls='step',i=None):
    out.append(gopen(i))
    out.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="9" class="{cls}"/>')
    text(cx,cy,lines); out.append('</g>')
def diamond(cx,cy,w,h,lines,i=None):
    pts=f'{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}'
    out.append(gopen(i))
    out.append(f'<polygon points="{pts}" class="gate"/>')
    text(cx,cy,lines); out.append('</g>')
def ell(cx,cy,rx,ry,lines,cls='term',i=None):
    out.append(gopen(i))
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="{cls}"/>')
    text(cx,cy,lines); out.append('</g>')
def line(pts,cls='edge',arrow=True,e=None):
    p=' '.join(f'{x},{y}' for x,y in pts)
    m=f' marker-end="url(#{MARK})"' if arrow else ''
    d=f' data-e="{e}"' if e else ''
    out.append(f'<polyline points="{p}" class="{cls}"{m}{d}/>')
def lab(x,y,t,cls='yn',e=None):
    d=f' data-e="{e}"' if e else ''
    out.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="middle"{d}>{esc(t)}</text>')
L=lambda t:(t,'lbl'); S=lambda t:(t,'sub')
cx=450; LX=130; RX=770
# nodes (To-Be)
ell(cx,42,92,22,[L('Khách gọi hotline')],i='start')
rect(cx,124,470,56,[L('IVR phát lời chào và menu'),S('Phím 1 Tư vấn & Đặt thuốc · 2 Tiêm chủng · 3 Xét nghiệm · 4 Góp ý')],i='menu')
rect(cx,206,300,44,[L('Khách phản hồi lượt 1')],i='r1')
diamond(cx,316,280,100,[L('Khách có bấm phím?')],i='gk1')
diamond(cx,456,280,100,[L('Khách có nói?')],i='gs')
diamond(cx,596,280,100,[L('Khớp lựa chọn menu?'),S('từ hoặc số 1–4')],i='gu1')
rect(cx,706,300,52,[L('IVR nhắc lại (lượt 2)')],i='rep')
rect(cx,786,300,44,[L('Khách phản hồi lượt 2')],i='r2')
diamond(cx,896,280,100,[L('Khách có bấm phím?')],i='gk2')
diamond(cx,1036,280,100,[L('Khớp lựa chọn menu?'),S('từ hoặc số 1–4')],i='gu2')
rect(cx,1180,300,52,[L('Chốt: Không nhận diện được')],'res',i='unrec')
rect(RX,316,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res',i='k1')
rect(RX,596,180,56,[L('Chốt lựa chọn lượt 1')],'res',i='i1')
rect(RX,896,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res',i='k2')
rect(RX,1036,180,56,[L('Chốt lựa chọn lượt 2')],'res',i='i2')
rect(LX,456,180,60,[L('Chốt: Khách hàng'),L('không tương tác')],'res',i='sil')
rect(LX,1180,180,60,[L('Chuyển máy về nhánh 1'),S('Tư vấn & Đặt thuốc')],'fb',i='fb')
rect(RX,1290,200,60,[L('Chuyển theo lựa chọn'),S('Nhánh 1, 2, 3, 4')],'go',i='go')
# spine edges
line([(cx,64),(cx,96)],e='e1'); line([(cx,152),(cx,184)],e='e2'); line([(cx,228),(cx,266)],e='e3')
line([(cx,366),(cx,406)],e='e4'); line([(cx,506),(cx,546)],e='e5'); line([(cx,646),(cx,680)],e='e6')
line([(cx,732),(cx,764)],e='e7'); line([(cx,808),(cx,846)],e='e8'); line([(cx,946),(cx,986)],e='e9')
line([(cx,1086),(cx,1154)],e='e10')
# branches right (Có)
for y,k in ((316,'ek1'),(596,'ei1'),(896,'ek2'),(1036,'ei2')):
    line([(cx+140,y),(RX-90,y)],e=k)
    lab(cx+165,y-8,'Có',e=k)
# Không down labels
for y,k in ((316,'e4'),(596,'e6'),(896,'e9'),(1036,'e10')):
    lab(cx+22,y+66,'Không','yn no',e=k)
lab(cx+22,456+66,'Có','yn',e='e5')
# D2 left = Không
line([(cx-140,456),(LX+90,456)],e='esil'); lab(cx-165,448,'Không','yn no',e='esil')
# left vertical S -> F, U -> F
line([(LX,486),(LX,1150)],'edge fbline',e='esf'); line([(cx-150,1180),(LX+90,1180)],'edge fbline',e='euf')
# bus
for y,k in ((316,'bk1'),(596,'bi1'),(896,'bk2'),(1036,'bi2')):
    line([(RX+90,y),(890,y)],'edge',False,e=k)
line([(890,316),(890,596)],'edge',False,e='bb1'); line([(890,596),(890,896)],'edge',False,e='bb2')
line([(890,896),(890,1036)],'edge',False,e='bb3'); line([(890,1036),(890,1290),(RX+100,1290)],e='bb4')
for y in (596,896,1036):
    out.append(f'<circle cx="890" cy="{y}" r="3.5" class="dot"/>')
svg='\n'.join(out)
out=[]
MARK='arA'
ell(cx,42,92,22,[L('Khách gọi hotline')],i='as')
rect(cx,124,470,56,[L('IVR phát lời chào và menu'),S('Phím 1 Tư vấn & Đặt thuốc · 2 Tiêm chủng · 3 Xét nghiệm · 4 Góp ý')],i='am')
diamond(cx,250,280,100,[L('Khách có bấm phím?'),S('trong 15 giây')],i='ag')
rect(RX,250,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res',i='ak')
rect(RX,400,200,60,[L('Chuyển máy theo phím'),S('Phím 1, 2, 3, 4')],'go',i='ago')
rect(cx,400,300,64,[L('Kết thúc: tính miss call LC'),S('hết lời chào mà khách chưa bấm')],'fb',i='amiss')
line([(cx,64),(cx,96)],e='a1'); line([(cx,152),(cx,200)],e='a2')
line([(cx+140,250),(RX-90,250)],e='ayes'); lab(cx+165,242,'Có',e='ayes')
line([(cx,300),(cx,368)],e='ano'); lab(cx+22,336,'Không','yn no',e='ano')
line([(RX,278),(RX,370)],e='ago_e')
svg_asis='\n'.join(out)
import json
from pathlib import Path

guide = Path(__file__).with_name('guide.html').read_text(encoding='utf-8')
HEAD=['start','e1','menu','e2','r1','e3','gk1']
SCN={
 'asis':[
  {'n':'Bấm phím','seq':['as','a1','am','a2','ag','ayes','ak','ago_e','ago'],'out':'Khách bấm phím trong 15 giây, chốt theo phím và chuyển máy theo phím.'},
  {'n':'Không bấm phím','seq':['as','a1','am','a2','ag','ano','amiss'],'out':'Hết lời chào 15 giây mà khách chưa bấm: tính miss call LC.'}],
 'tobe':[
  {'n':'Bấm phím ngay','seq':HEAD+['ek1','k1','bk1','bb1','bb2','bb3','bb4','go'],'out':'Khách bấm phím ở lượt 1, lấy theo phím và chuyển máy theo phím.'},
  {'n':'Im lặng','seq':HEAD+['e4','gs','esil','sil','esf','fb'],'out':'Khách không bấm, không nói: chốt "Khách hàng không tương tác", chuyển máy về nhánh 1.'},
  {'n':'Nói khớp menu ngay','seq':HEAD+['e4','gs','e5','gu1','ei1','i1','bi1','bb2','bb3','bb4','go'],'out':'Ví dụ khách nói "hai" ở lượt 1, IVR khớp lựa chọn 2 và chuyển Vaccine.'},
  {'n':'Nói khớp menu sau khi hỏi lại','seq':HEAD+['e4','gs','e5','gu1','e6','rep','e7','r2','e8','gk2','e9','gu2','ei2','i2','bi2','bb4','go'],'out':'Lượt 1 không khớp nên IVR hỏi lại. Lượt 2 khách nói "ba", IVR chuyển Lab.'},
  {'n':'Nói không khớp cả hai lượt','seq':HEAD+['e4','gs','e5','gu1','e6','rep','e7','r2','e8','gk2','e9','gu2','e10','unrec','euf','fb'],'out':'Lượt 2 vẫn không khớp: chốt "Không nhận diện được", chuyển máy về nhánh 1.'},
  {'n':'Bấm phím ở lượt 2','seq':HEAD+['e4','gs','e5','gu1','e6','rep','e7','r2','e8','gk2','ek2','k2','bk2','bb3','bb4','go'],'out':'Sau khi IVR nhắc lại, khách bấm phím ở lượt 2: lấy theo phím, chuyển máy theo phím.'}]}
JS = r'''<script>
(function(){
var SC=__SC__;
var r=document.documentElement,bs=document.querySelectorAll('.tg button');
function set(t){r.setAttribute('data-theme',t);bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.t===t?'true':'false')});}
var t='light';try{var v=localStorage.getItem('ivr-theme');if(v==='dark'||v==='light')t=v;}catch(e){}
set(t);
bs.forEach(function(b){b.addEventListener('click',function(){set(b.dataset.t);try{localStorage.setItem('ivr-theme',b.dataset.t);}catch(e){}});});
var tabs=Array.from(document.querySelectorAll('.tabs button'));
function showTab(){
  var hash=location.hash.slice(1);
  var section=hash.startsWith('guide-')?document.getElementById(hash):null;
  var panel=section?'guide':hash;
  if(!tabs.some(function(tab){return tab.dataset.p===panel;}))panel='asis';
  tabs.forEach(function(tab){
    var selected=tab.dataset.p===panel;
    tab.setAttribute('aria-selected',String(selected));
    tab.tabIndex=selected?0:-1;
    document.getElementById('p-'+tab.dataset.p).hidden=!selected;
  });
  if(section){section.focus({preventScroll:true});section.scrollIntoView();}
}
tabs.forEach(function(tab,index){
  tab.addEventListener('click',function(){location.hash=tab.dataset.p;});
  tab.addEventListener('keydown',function(event){
    var next={ArrowLeft:(index+tabs.length-1)%tabs.length,ArrowRight:(index+1)%tabs.length,Home:0,End:tabs.length-1}[event.key];
    if(next===undefined)return;
    event.preventDefault();
    tabs[next].focus();
    tabs[next].click();
  });
});
window.addEventListener('hashchange',showTab);
showTab();
var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var timers={};
function clear(k){(timers[k]||[]).forEach(clearTimeout);timers[k]=[];var sv=document.getElementById('svg-'+k);sv.classList.remove('dim');sv.querySelectorAll('.on').forEach(function(n){n.classList.remove('on');});}
function mark(sv,id){sv.querySelectorAll('[data-n="'+id+'"],[data-e="'+id+'"]').forEach(function(n){n.classList.add('on');});}
function play(k,i){
  clear(k);var sv=document.getElementById('svg-'+k),out=document.querySelector('[data-o="'+k+'"]'),it=SC[k][i];
  sv.classList.add('dim');out.textContent='';
  it.seq.forEach(function(id,j){
    if(calm){mark(sv,id);return;}
    timers[k].push(setTimeout(function(){mark(sv,id);},j*260));
  });
  var done=function(){out.textContent=it.out;};
  if(k==='tobe'){
    var cases=['day-key','day-silence','day-speech','day-retry','day-fallback','day-retry'];
    var link=document.getElementById('tobe-guide-link');
    link.href='#guide-'+cases[i];
    link.hidden=false;
  }
  if(calm)done();else timers[k].push(setTimeout(done,it.seq.length*260));
}
Object.keys(SC).forEach(function(k){
  var box=document.querySelector('.sc[data-k="'+k+'"]'),out=document.querySelector('[data-o="'+k+'"]');
  out.textContent='Chọn một tình huống để xem cuộc gọi đi qua những bước nào.';
  var all=document.createElement('button');all.type='button';all.textContent='Toàn bộ luồng';all.setAttribute('aria-pressed','true');box.appendChild(all);
  var btns=[all];
  all.addEventListener('click',function(){clear(k);btns.forEach(function(b){b.setAttribute('aria-pressed',b===all?'true':'false');});out.textContent='Chọn một tình huống để xem cuộc gọi đi qua những bước nào.';if(k==='tobe')document.getElementById('tobe-guide-link').hidden=true;});
  SC[k].forEach(function(it,i){
    var b=document.createElement('button');b.type='button';b.textContent=it.n;b.setAttribute('aria-pressed','false');box.appendChild(b);btns.push(b);
    b.addEventListener('click',function(){btns.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});play(k,i);});
  });
});
})();
</script>
'''
doc=f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Luồng IVR Callbot</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{
  /* layout: một cột đọc, sơ đồ dọc ở giữa, ghi chú bên dưới */
  --bg:#f6f7f9; --ink:#1b2330; --muted:#5a6678; --line:#66758b;
  --gate-f:#fff3d1; --gate-s:#c28f12; --step-f:#ffffff; --step-s:#8c9db6;
  --res-f:#e6f0fb; --res-s:#4f86c6; --fb-f:#fde7e5; --fb-s:#c0504d;
  --go-f:#e2f4e6; --go-s:#3f9a57; --term-f:#eceff3; --term-s:#7b8798;
  --card:#ffffff; --card-s:#dfe4ec; --acc:#1d6fd8;
  --font:'Be Vietnam Pro',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  color-scheme:light;
}}
:root[data-theme="dark"]{{
  --bg:#12161c; --ink:#e7ebf1; --muted:#a3adbb; --line:#8795a9;
  --gate-f:#3a3016; --gate-s:#d4a62f; --step-f:#1b222c; --step-s:#5c6b82;
  --res-f:#16283d; --res-s:#5f9be0; --fb-f:#3d1d1c; --fb-s:#e07a76;
  --go-f:#15321e; --go-s:#58b873; --term-f:#242b36; --term-s:#8b97a8;
  --card:#1a2029; --card-s:#2c3542; --acc:#6fa8ff; color-scheme:dark;
}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}}
.tg{{display:inline-flex;border:1px solid var(--card-s);border-radius:999px;background:var(--card);padding:3px;flex:none}}
.tg button{{font:600 13px var(--font);color:var(--muted);background:none;border:0;border-radius:999px;padding:6px 14px;cursor:pointer}}
.tg button[aria-pressed="true"]{{background:var(--ink);color:var(--bg)}}
.tg button:focus-visible{{outline:2px solid var(--res-s);outline-offset:2px}}
.tabs{{display:inline-flex;border:1px solid var(--card-s);border-radius:999px;background:var(--card);padding:3px;margin:0 0 14px}}
.tabs button{{font:600 13px var(--font);color:var(--muted);background:none;border:0;border-radius:999px;padding:7px 16px;cursor:pointer}}
.tabs button[aria-selected="true"]{{background:var(--ink);color:var(--bg)}}
.tabs button:focus-visible{{outline:2px solid var(--res-s);outline-offset:2px}}
[hidden]{{display:none!important}}
.sc{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px}}
.sc button{{font:500 13px var(--font);color:var(--ink);background:var(--bg);border:1px solid var(--card-s);border-radius:999px;padding:6px 13px;cursor:pointer}}
.sc button:hover{{border-color:var(--acc)}}
.sc button[aria-pressed="true"]{{background:var(--acc);border-color:var(--acc);color:#fff}}
.sc button:focus-visible{{outline:2px solid var(--acc);outline-offset:2px}}
.out{{min-height:1.5em;margin:4px 2px 10px;font-size:14px;color:var(--muted)}}
svg [data-n],svg [data-e]{{transition:opacity .25s}}
svg.dim [data-n],svg.dim [data-e]{{opacity:.22}}
svg.dim .on{{opacity:1}}
svg .on rect,svg .on polygon,svg .on ellipse{{stroke:var(--acc);stroke-width:2.8}}
svg polyline.on{{stroke:var(--acc);stroke-width:3}}
svg text.on{{fill:var(--acc)}}
@media (prefers-reduced-motion:reduce){{svg [data-n],svg [data-e]{{transition:none}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);line-height:1.55}}
main{{max-width:980px;margin:0 auto;padding:28px 16px 48px}}
h1{{font-size:26px;margin:0 0 6px;text-wrap:balance}}
.lead{{margin:0 0 12px;max-width:78ch}}
.cmp{{background:var(--card);border:1px solid var(--card-s);border-radius:12px;overflow-x:auto;margin:0 0 22px}}
.cmp table{{border-collapse:collapse;width:100%;font-size:14px}}
.cmp th,.cmp td{{text-align:left;vertical-align:top;padding:10px 14px;border-bottom:1px solid var(--card-s)}}
.cmp tr:last-child td{{border-bottom:0}}
.cmp th{{font-weight:600;color:var(--muted);font-size:13px}}
.cmp td:first-child{{font-weight:600;white-space:nowrap}}
figure{{margin:0;background:var(--card);border:1px solid var(--card-s);border-radius:14px;padding:12px;overflow-x:auto}}
svg{{display:block;margin:0 auto;max-width:100%;height:auto;min-width:640px}}
figcaption{{color:var(--muted);font-size:14px;margin-top:8px;padding:0 4px}}
.step{{fill:var(--step-f);stroke:var(--step-s);stroke-width:1.4}}
.gate{{fill:var(--gate-f);stroke:var(--gate-s);stroke-width:1.6}}
.res{{fill:var(--res-f);stroke:var(--res-s);stroke-width:1.4}}
.fb{{fill:var(--fb-f);stroke:var(--fb-s);stroke-width:1.6}}
.go{{fill:var(--go-f);stroke:var(--go-s);stroke-width:1.8}}
.term{{fill:var(--term-f);stroke:var(--term-s);stroke-width:1.4}}
.lbl{{font:600 13px var(--font);fill:var(--ink)}}
.sub{{font:400 11px var(--font);fill:var(--muted)}}
.yn{{font:700 12px var(--font);fill:var(--go-s)}}
.yn.no{{fill:var(--fb-s)}}
.edge{{fill:none;stroke:var(--line);stroke-width:1.6;stroke-linejoin:round}}
.fbline{{stroke:var(--fb-s);stroke-dasharray:5 4}}
.dot{{fill:var(--line)}}
marker path{{fill:var(--line)}}
.notes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin-top:18px}}
.note{{background:var(--card);border:1px solid var(--card-s);border-radius:12px;padding:14px 16px}}
.note h2{{font-size:15px;margin:0 0 8px}}
.note ul{{margin:0;padding-left:18px}}
.note li{{margin:4px 0;font-size:14px}}
.note.ask{{border-left:4px solid var(--fb-s)}}
.note.src{{border-left:4px solid var(--res-s)}}
.tabs{{flex-wrap:wrap}}
#p-guide a,#tobe-guide-link{{color:var(--acc)}}
#p-guide h2{{margin-top:30px}}
#p-guide h3{{margin-bottom:4px}}
#p-guide p{{max-width:80ch}}
#p-guide [id]{{scroll-margin-top:16px}}
#p-guide [tabindex]:focus-visible{{outline:2px solid var(--acc);outline-offset:4px}}
.guide-card{{background:var(--card);border:1px solid var(--card-s);border-radius:12px;padding:0 16px 8px;margin:12px 0}}
.guide-callout{{border-left:4px solid var(--acc);padding:8px 14px;background:var(--card)}}
@media(max-width:560px){{.top{{flex-wrap:wrap;margin-bottom:12px}}}}
</style>
</head>
<body>
<main>
<div class="top"><div><h1>Luồng IVR của Callbot</h1>
<p class="lead">Một cuộc gọi vào hotline Long Châu 1800 6928 đi qua những bước nào khi khách bấm phím (As-Is) và khi có Voice Bot (To-Be). Hai luồng khác nhau ở bốn tình huống:</p>
<div class="cmp"><table>
<thead><tr><th>Tình huống</th><th>As-Is</th><th>To-Be</th></tr></thead>
<tbody>
<tr><td>Khách bấm phím</td><td>Chuyển máy theo phím.</td><td>Giữ nguyên. Bấm ở lượt nào cũng lấy theo phím.</td></tr>
<tr><td>Khách im lặng</td><td>Hết lời chào 15 giây mà chưa bấm thì tính miss call LC.</td><td>Chốt "Khách hàng không tương tác", chuyển máy về nhánh 1.</td></tr>
<tr><td>Khách nói</td><td>Không nhận giọng nói.</td><td>IVR dò từ hoặc chữ số tương ứng với lựa chọn 1–4. Không khớp ở lượt 1 thì hỏi lại một lần.</td></tr>
<tr><td>Lượt 2 vẫn không khớp</td><td>Không có bước này.</td><td>Chốt "Không nhận diện được", chuyển máy về nhánh 1.</td></tr>
</tbody></table></div></div>
<div class="tg" role="group" aria-label="Giao diện"><button type="button" data-t="light" aria-pressed="true">Sáng</button><button type="button" data-t="dark" aria-pressed="false">Tối</button></div></div>
<div class="tabs" role="tablist" aria-label="Luồng">
<button type="button" role="tab" id="tab-asis" data-p="asis" aria-controls="p-asis" aria-selected="true">As-Is: khách tự bấm phím</button>
<button type="button" role="tab" id="tab-tobe" data-p="tobe" aria-controls="p-tobe" aria-selected="false" tabindex="-1">To-Be: Voice Bot</button>
<button type="button" role="tab" id="tab-guide" data-p="guide" aria-controls="p-guide" aria-selected="false" tabindex="-1">User Guide</button>
</div>
<figure id="p-asis" role="tabpanel" aria-labelledby="tab-asis">
<div class="sc" data-k="asis" role="group" aria-label="Tình huống As-Is"></div><p class="out" data-o="asis" aria-live="polite"></p>
<svg id="svg-asis" viewBox="0 0 920 450" role="img" aria-label="Luồng As-Is: khách nghe lời chào và menu; bấm phím trong 15 giây thì chuyển máy theo phím; không bấm thì tính miss call LC.">
<defs><marker id="arA" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg_asis}
</svg>
<figcaption>Luồng hiện tại của tổng đài bấm phím. Khách không bấm phím sau khi hết lời chào 15 giây thì tính miss call LC.</figcaption>
</figure>
<figure id="p-tobe" role="tabpanel" aria-labelledby="tab-tobe" hidden>

<div class="sc" data-k="tobe" role="group" aria-label="Tình huống To-Be"></div><p class="out" data-o="tobe" aria-live="polite"></p>
<p><a id="tobe-guide-link" href="#guide" hidden>Xem cách test và đối soát tình huống này</a></p>
<svg id="svg-tobe" viewBox="0 0 920 1340" role="img" aria-label="Luồng IVR ngày: nhận phím 1–4 hoặc từ và số tương ứng. Im lặng lượt đầu chuyển về nhánh 1. Nếu lời nói không khớp, IVR hỏi lại một lần rồi chuyển về nhánh 1 nếu vẫn không khớp.">
<defs><marker id="arT" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg}
</svg>
<figcaption>Nét đứt đỏ là đường chuyển về nhánh 1 (Tư vấn & Đặt thuốc).</figcaption>
</figure>
{guide}
</main>
{JS.replace('__SC__',json.dumps(SCN,ensure_ascii=False))}</body>
</html>'''
open('index.html','w',encoding='utf-8').write(doc)
print(len(doc))
