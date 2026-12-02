import html
def esc(s): return html.escape(s, quote=False)
out=[]
def text(cx,cy,lines,cls='lbl',sub=None):
    # lines: list of (text,class)
    n=len(lines); lh=16
    y0=cy-(n-1)*lh/2+4
    for i,(t,c) in enumerate(lines):
        out.append(f'<text x="{cx}" y="{y0+i*lh:.1f}" class="{c}" text-anchor="middle">{esc(t)}</text>')
def rect(cx,cy,w,h,lines,cls='step'):
    out.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="9" class="{cls}"/>')
    text(cx,cy,lines)
def diamond(cx,cy,w,h,lines):
    pts=f'{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}'
    out.append(f'<polygon points="{pts}" class="gate"/>')
    text(cx,cy,lines)
def ell(cx,cy,rx,ry,lines,cls='term'):
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="{cls}"/>')
    text(cx,cy,lines)
def line(pts,cls='edge',arrow=True):
    p=' '.join(f'{x},{y}' for x,y in pts)
    m=' marker-end="url(#ar)"' if arrow else ''
    out.append(f'<polyline points="{p}" class="{cls}"{m}/>')
def lab(x,y,t,cls='yn'):
    out.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="middle">{esc(t)}</text>')
L=lambda t:(t,'lbl'); S=lambda t:(t,'sub')
cx=450; LX=130; RX=770
# nodes
ell(cx,42,92,22,[L('Khách gọi hotline')])
rect(cx,124,470,56,[L('IVR phát lời chào và menu'),S('Phím 1 Tư vấn & Đặt thuốc · 2 Tiêm chủng · 3 Xét nghiệm · 4 Góp ý')])
rect(cx,206,300,44,[L('Khách phản hồi lượt 1')])
diamond(cx,316,280,100,[L('Khách có bấm phím?')])
diamond(cx,456,280,100,[L('Khách có nói?')])
diamond(cx,596,280,100,[L('Bot hiểu ý khách?'),S('độ tin cậy từ 0,9 trở lên')])
rect(cx,706,300,52,[L('IVR nhắc lại (lượt 2)')])
rect(cx,786,300,44,[L('Khách phản hồi lượt 2')])
diamond(cx,896,280,100,[L('Khách có bấm phím?')])
diamond(cx,1036,280,100,[L('Bot hiểu ý khách?'),S('độ tin cậy từ 0,9 trở lên')])
rect(cx,1180,300,52,[L('Chốt: Không nhận diện được')],'res')
rect(RX,316,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res')
rect(RX,596,180,56,[L('Chốt intent lượt 1')],'res')
rect(RX,896,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res')
rect(RX,1036,180,56,[L('Chốt intent lượt 2')],'res')
rect(LX,456,180,60,[L('Chốt: Khách hàng'),L('không tương tác')],'res')
rect(LX,1180,180,60,[L('Chuyển máy về nhánh 1'),S('Tư vấn & Đặt thuốc')],'fb')
rect(RX,1290,200,60,[L('Chuyển máy theo intent'),S('Phím 1, 2, 3, 4')],'go')
# spine edges
line([(cx,64),(cx,96)]); line([(cx,152),(cx,184)]); line([(cx,228),(cx,266)])
line([(cx,366),(cx,406)]); line([(cx,506),(cx,546)]); line([(cx,646),(cx,680)])
line([(cx,732),(cx,764)]); line([(cx,808),(cx,846)]); line([(cx,946),(cx,986)])
line([(cx,1086),(cx,1154)])
# branches right (Có)
for y in (316,596,896,1036):
    line([(cx+140,y),(RX-90,y)])
    lab(cx+165,y-8,'Có')
# Không down labels
for y in (316,596,896,1036):
    lab(cx+22,y+66,'Không','yn no')
lab(cx+22,456+66,'Có','yn')
# D2 left = Không
line([(cx-140,456),(LX+90,456)]); lab(cx-165,448,'Không','yn no')
# left vertical S -> F, U -> F
line([(LX,486),(LX,1150)],'edge fbline'); line([(cx-150,1180),(LX+90,1180)],'edge fbline')
# bus
for y in (316,596,896,1036):
    line([(RX+90,y),(890,y)],'edge',False)
line([(890,316),(890,1290),(RX+100,1290)])
for y in (596,896,1036):
    out.append(f'<circle cx="890" cy="{y}" r="3.5" class="dot"/>')
svg='\n'.join(out)
out=[]
ell(cx,42,92,22,[L('Khách gọi hotline')])
rect(cx,124,470,56,[L('IVR phát lời chào và menu'),S('Phím 1 Tư vấn & Đặt thuốc · 2 Tiêm chủng · 3 Xét nghiệm · 4 Góp ý')])
diamond(cx,250,280,100,[L('Khách có bấm phím?'),S('trong 15 giây')])
rect(RX,250,180,56,[L('Chốt theo phím bấm'),S('Phím 1, 2, 3 hoặc 4')],'res')
rect(RX,400,200,60,[L('Chuyển máy theo phím'),S('Phím 1, 2, 3, 4')],'go')
rect(cx,400,300,64,[L('Kết thúc: tính miss call LC'),S('hết lời chào mà khách chưa bấm')],'fb')
line([(cx,64),(cx,96)]); line([(cx,152),(cx,200)])
line([(cx+140,250),(RX-90,250)]); lab(cx+165,242,'Có')
line([(cx,300),(cx,368)]); lab(cx+22,336,'Không','yn no')
line([(RX,278),(RX,370)])
svg_asis='\n'.join(out)
JS = r'''<script>
(function(){
var r=document.documentElement,bs=document.querySelectorAll('.tg button');
function set(t){r.setAttribute('data-theme',t);bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.t===t?'true':'false')});}
var t='light';try{var v=localStorage.getItem('ivr-theme');if(v==='dark'||v==='light')t=v;}catch(e){}
set(t);
bs.forEach(function(b){b.addEventListener('click',function(){set(b.dataset.t);try{localStorage.setItem('ivr-theme',b.dataset.t);}catch(e){}});});
var tabs=document.querySelectorAll('.tabs button');
function show(p){tabs.forEach(function(b){b.setAttribute('aria-selected',b.dataset.p===p?'true':'false')});['asis','tobe'].forEach(function(k){document.getElementById('p-'+k).hidden=(k!==p);});try{history.replaceState(null,'','#'+p);}catch(e){}}
tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.p);});});
var h=(location.hash||'').slice(1);if(h==='tobe')show('tobe');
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
  --card:#ffffff; --card-s:#dfe4ec;
  --font:'Be Vietnam Pro',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  color-scheme:light;
}}
:root[data-theme="dark"]{{
  --bg:#12161c; --ink:#e7ebf1; --muted:#a3adbb; --line:#8795a9;
  --gate-f:#3a3016; --gate-s:#d4a62f; --step-f:#1b222c; --step-s:#5c6b82;
  --res-f:#16283d; --res-s:#5f9be0; --fb-f:#3d1d1c; --fb-s:#e07a76;
  --go-f:#15321e; --go-s:#58b873; --term-f:#242b36; --term-s:#8b97a8;
  --card:#1a2029; --card-s:#2c3542; color-scheme:dark;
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
#ar path{{fill:var(--line)}}
.notes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin-top:18px}}
.note{{background:var(--card);border:1px solid var(--card-s);border-radius:12px;padding:14px 16px}}
.note h2{{font-size:15px;margin:0 0 8px}}
.note ul{{margin:0;padding-left:18px}}
.note li{{margin:4px 0;font-size:14px}}
.note.ask{{border-left:4px solid var(--fb-s)}}
.note.src{{border-left:4px solid var(--res-s)}}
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
<tr><td>Khách nói</td><td>Không nhận giọng nói.</td><td>Bot nhận diện. Độ tin cậy từ 0,9 thì chuyển theo intent; thấp hơn thì nhắc lại một lần.</td></tr>
<tr><td>Bot vẫn không hiểu</td><td>Không có bước này.</td><td>Chốt "Không nhận diện được", chuyển máy về nhánh 1.</td></tr>
</tbody></table></div></div>
<div class="tg" role="group" aria-label="Giao diện"><button type="button" data-t="light" aria-pressed="true">Sáng</button><button type="button" data-t="dark" aria-pressed="false">Tối</button></div></div>
<div class="tabs" role="tablist" aria-label="Luồng">
<button type="button" role="tab" id="tab-asis" data-p="asis" aria-selected="true">As-Is: khách tự bấm phím</button>
<button type="button" role="tab" id="tab-tobe" data-p="tobe" aria-selected="false">To-Be: Voice Bot</button>
</div>
<figure id="p-asis" role="tabpanel" aria-labelledby="tab-asis">
<svg viewBox="0 0 920 450" role="img" aria-label="Luồng As-Is: khách nghe lời chào và menu; bấm phím trong 15 giây thì chuyển máy theo phím; không bấm thì tính miss call LC.">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg_asis}
</svg>
<figcaption>Luồng hiện tại của tổng đài bấm phím. Khách không bấm phím sau khi hết lời chào 15 giây thì tính miss call LC.</figcaption>
</figure>
<figure id="p-tobe" role="tabpanel" aria-labelledby="tab-tobe" hidden>

<svg viewBox="0 0 920 1340" role="img" aria-label="Luồng IVR: bấm phím thì chốt theo phím; im lặng thì fallback về nhánh 1; nói mà bot chưa hiểu thì IVR nhắc lại một lần, vẫn chưa hiểu thì fallback về nhánh 1.">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
{svg}
</svg>
<figcaption>Nét đứt đỏ là đường chuyển về nhánh 1 (Tư vấn & Đặt thuốc).</figcaption>
</figure>
</main>
{JS}</body>
</html>'''
open('index.html','w',encoding='utf-8').write(doc)
print(len(doc))
