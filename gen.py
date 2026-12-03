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
# To-Be diagrams mirror the public-facing branches of the two JSON scenarios.
def tobe_flow(night=False):
    global out, MARK
    out=[]
    MARK='arN' if night else 'arT'
    ell(cx,40,92,22,[L('Khách gọi hotline')],i='start')
    rect(cx,126,250,62,[L('Lời chào đêm' if night else 'Lời chào ngày'),S('Nhận phím và giọng nói ở lượt 1')],i='first')
    rect(cx,286,250,62,[L('IVR hỏi lại'),S('Nhận phím và giọng nói ở lượt 2')],i='second')
    line([(cx,62),(cx,95)],e='start-first')
    line([(cx,157),(cx,255)],e='retry')
    lab(cx+100,205,'Phím khác hoặc lời nói không khớp','yn no',e='retry')
    first_result=[L('Kết thúc ngay'),S('Status: Im lặng')] if night else [L('Chuyển về Thuốc'),S('Intent 1: Silence')]
    rect(LX,126,210,62,first_result,'term' if night else 'fb',i='first-silent')
    line([(cx-125,126),(LX+105,126)],e='silence')
    lab(285,114,'Im lặng','yn no',e='silence')
    selected=[L('Chuyển nhóm bác sĩ'),S('Tiêm chủng')] if night else [L('Chuyển theo lựa chọn'),S('Thuốc · Vaccine · Lab · CSKH')]
    for y,turn in ((126,'1'),(286,'2')):
        rect(RX,y,216,62,selected,'go',i='selected-'+turn)
        line([(cx+125,y),(RX-108,y)],e='match-'+turn)
        lab(630,y-12,'Khớp 2' if night else 'Khớp 1–4',e='match-'+turn)
    if night:
        rect(LX,404,210,70,[L('Phát thông báo'),L('rồi kết thúc'),S('Dịch vụ ban ngày')],'term',i='day-services')
        line([(cx-125,147),(270,147),(270,388),(LX+105,388)],e='day-1')
        lab(284,172,'Khớp 1, 3, 4',e='day-1')
        line([(cx-125,286),(300,286),(300,420),(LX+105,420)],e='day-2')
        lab(294,274,'Khớp 1, 3, 4',e='day-2')
    rect(cx,462,250,62,
         [L('Phát thông báo rồi kết thúc'),S('Im lặng / Thao tác khác hướng dẫn')] if night else [L('Chuyển về Thuốc'),S('Intent 2: Silence hoặc Unrecognized')],
         'term' if night else 'fb',i='second-fallback')
    line([(cx,317),(cx,431)],e='fallback')
    lab(cx+135,370,'Im lặng, phím khác hoặc lời nói không khớp','yn no',e='fallback')
    return '\n'.join(out)

svg=tobe_flow()
svg_night=tobe_flow(night=True)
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
HEAD=['start','start-first','first']
RETRY=HEAD+['retry','second']
SCN={
 'asis':[
  {'n':'Bấm phím','seq':['as','a1','am','a2','ag','ayes','ak','ago_e','ago'],'out':'Khách bấm phím trong 15 giây, chốt theo phím và chuyển máy theo phím.'},
  {'n':'Không bấm phím','seq':['as','a1','am','a2','ag','ano','amiss'],'out':'Hết lời chào 15 giây mà khách chưa bấm: tính miss call LC.'}],
 'tobe':[
  {'n':'Bấm phím ngay','seq':HEAD+['match-1','selected-1'],'case':'day-key','out':'Bấm 1, 2, 3 hoặc 4 ở lượt 1 để chuyển tới Thuốc, Vaccine, Lab hoặc CSKH.'},
  {'n':'Im lặng lượt 1','seq':HEAD+['silence','first-silent'],'case':'day-silence','out':'Ghi Silence ở lượt 1 và chuyển về Thuốc ngay.'},
  {'n':'Nói khớp menu ngay','seq':HEAD+['match-1','selected-1'],'case':'day-speech','out':'Ví dụ khách nói “hai”, IVR chuyển Vaccine.'},
  {'n':'Nói khớp sau khi hỏi lại','seq':RETRY+['match-2','selected-2'],'case':'day-retry','out':'Lượt 1 không khớp. Lượt 2 khách nói “ba”, IVR chuyển Lab.'},
  {'n':'Sai hoặc im lặng sau khi hỏi lại','seq':RETRY+['fallback','second-fallback'],'case':'day-fallback','out':'Ví dụ bấm 9 rồi im lặng. IVR ghi Unrecognized ở lượt 1 và Silence ở lượt 2, rồi chuyển về Thuốc.'},
  {'n':'Bấm phím ở lượt 2','seq':RETRY+['match-2','selected-2'],'case':'day-retry','out':'Sau lời nhắc, bấm phím 1–4 để chuyển theo lựa chọn.'}],
 'night':[
  {'n':'Chọn 2 ở lượt 1','seq':HEAD+['match-1','selected-1'],'case':'night','out':'Bấm 2 hoặc nói “hai” để chuyển nhóm bác sĩ tiêm chủng.'},
  {'n':'Chọn 1, 3 hoặc 4 ở lượt 1','seq':HEAD+['day-1','day-services'],'case':'night','out':'IVR báo các nhóm dịch vụ ban ngày rồi kết thúc.'},
  {'n':'Im lặng lượt 1','seq':HEAD+['silence','first-silent'],'case':'night','out':'IVR ghi Im lặng và kết thúc ngay.'},
  {'n':'Chọn 2 sau khi hỏi lại','seq':RETRY+['match-2','selected-2'],'case':'night','out':'IVR hỏi lại sau input sai. Khách chọn 2 ở lượt 2 và được chuyển nhóm bác sĩ tiêm chủng.'},
  {'n':'Chọn 1, 3 hoặc 4 sau khi hỏi lại','seq':RETRY+['day-2','day-services'],'case':'night','out':'Chọn nhóm dịch vụ ban ngày ở lượt 2. IVR phát thông báo rồi kết thúc.'},
  {'n':'Sai hoặc im lặng sau khi hỏi lại','seq':RETRY+['fallback','second-fallback'],'case':'night','out':'IVR ghi Im lặng hoặc Thao tác khác hướng dẫn, phát thông báo rồi kết thúc.'}]}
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
  if(it.case){
    var link=document.querySelector('[data-guide="'+k+'"]');
    link.href='#guide-'+it.case;
    link.hidden=false;
  }
  if(calm)done();else timers[k].push(setTimeout(done,it.seq.length*260));
}
Object.keys(SC).forEach(function(k){
  var box=document.querySelector('.sc[data-k="'+k+'"]'),out=document.querySelector('[data-o="'+k+'"]');
  out.textContent='Chọn một tình huống để xem cuộc gọi đi qua những bước nào.';
  var all=document.createElement('button');all.type='button';all.textContent='Toàn bộ luồng';all.setAttribute('aria-pressed','true');box.appendChild(all);
  var btns=[all];
  all.addEventListener('click',function(){clear(k);btns.forEach(function(b){b.setAttribute('aria-pressed',b===all?'true':'false');});out.textContent='Chọn một tình huống để xem cuộc gọi đi qua những bước nào.';var link=document.querySelector('[data-guide="'+k+'"]');if(link)link.hidden=true;});
  SC[k].forEach(function(it,i){
    var b=document.createElement('button');b.type='button';b.textContent=it.n;b.setAttribute('aria-pressed','false');box.appendChild(b);btns.push(b);
    b.addEventListener('click',function(){btns.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});play(k,i);});
  });
});
var shifts=document.querySelectorAll('[data-shift]');
shifts.forEach(function(button){
  button.addEventListener('click',function(){
    shifts.forEach(function(option){
      var selected=option===button;
      option.setAttribute('aria-pressed',String(selected));
      document.getElementById(option.getAttribute('aria-controls')).hidden=!selected;
    });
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
#p-guide a,[data-guide]{{color:var(--acc)}}
.shift-picker{{margin-bottom:12px}}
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
<p class="lead">Một cuộc gọi vào hotline Long Châu 1800 6928 đi qua những bước nào với IVR bấm phím (As-Is) và IVR nhận cả phím bấm và giọng nói (To-Be).</p>
<div class="cmp"><table>
<thead><tr><th>Tình huống</th><th>As-Is</th><th>To-Be ban ngày</th></tr></thead>
<tbody>
<tr><td>Khách bấm phím</td><td>Chuyển máy theo phím.</td><td>Phím 1–4 chuyển theo lựa chọn. Phím khác ở lượt 1 đi tới bước hỏi lại.</td></tr>
<tr><td>Khách im lặng lượt 1</td><td>Hết lời chào 15 giây mà chưa bấm thì tính miss call LC.</td><td>Ghi Silence, chuyển máy về nhánh Thuốc ngay.</td></tr>
<tr><td>Khách nói</td><td>Không nhận giọng nói.</td><td>IVR dò từ hoặc chữ số tương ứng với lựa chọn 1–4. Không khớp ở lượt 1 thì hỏi lại một lần.</td></tr>
<tr><td>Lượt 2 sai hoặc im lặng</td><td>Không có bước này.</td><td>Ghi Unrecognized hoặc Silence, chuyển máy về nhánh Thuốc.</td></tr>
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
<section id="p-tobe" role="tabpanel" aria-labelledby="tab-tobe" hidden>
<div class="sc shift-picker" role="group" aria-label="Chọn khung giờ">
<button type="button" data-shift="day" aria-pressed="true" aria-controls="flow-day">Ngày · 08:00 đến trước 22:00</button>
<button type="button" data-shift="night" aria-pressed="false" aria-controls="flow-night">Đêm · 22:00 đến trước 08:00 hôm sau</button>
</div>
<figure id="flow-day">
<div class="sc" data-k="tobe" role="group" aria-label="Tình huống To-Be"></div><p class="out" data-o="tobe" aria-live="polite"></p>
<p><a data-guide="tobe" href="#guide" hidden>Xem cách test và đối soát tình huống này</a></p>
<svg id="svg-tobe" viewBox="0 0 920 515" role="img" aria-label="Luồng IVR ngày. Chọn 1 đến 4 để chuyển nhánh. Im lặng lượt đầu về Thuốc. Phím khác hoặc lời nói không khớp thì hỏi lại một lần. Lượt hai vẫn sai hoặc im lặng thì về Thuốc.">
<defs><marker id="arT" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg}
</svg>
<figcaption>Nhánh 1 Thuốc · 2 Vaccine · 3 Lab · 4 CSKH. Nguồn nhánh IVR: scenario 3767.</figcaption>
</figure>
<figure id="flow-night" hidden>
<div class="sc" data-k="night" role="group" aria-label="Tình huống To-Be ban đêm"></div><p class="out" data-o="night" aria-live="polite"></p>
<p><a data-guide="night" href="#guide-night" hidden>Xem cách test luồng đêm</a></p>
<svg id="svg-night" viewBox="0 0 920 515" role="img" aria-label="Luồng IVR đêm. Chọn 2 để chuyển nhóm bác sĩ tiêm chủng. Chọn 1, 3 hoặc 4 nghe thông báo rồi kết thúc. Im lặng lượt đầu kết thúc ngay. Input sai được hỏi lại một lần.">
<defs><marker id="arN" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg_night}
</svg>
<figcaption>Chọn 2 mới chuyển nhóm bác sĩ tiêm chủng. Nguồn nhánh IVR: scenario 3817.</figcaption>
</figure>
</section>
{guide}
</main>
{JS.replace('__SC__',json.dumps(SCN,ensure_ascii=False))}</body>
</html>'''
open('index.html','w',encoding='utf-8').write(doc)
print(len(doc))
