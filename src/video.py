"""Dựng v.html: các cảnh, chữ và ưu đãi. Thời gian lấy từ timeline.py theo giọng đọc."""
from timeline import END, SAY, SCENES, dur
from toon import MOUTHS, TALK, scene

# ảnh, tên, biệt danh, câu dẫn, bề rộng ảnh, vị trí ngang, vị trí dọc
ppl=[('1','Phong','','Máy cũ đừng bỏ!',1515,-105,-310),('4','Khương','“Bé Na”','Muốn trả chậm?',1206,-130,-26),('5','Việt','“Tuấn Trần”','Sắm laptop cho con?',1206,-190,-30),('6','Diễm','“Diễm xưa”','Đồng hồ, phụ kiện?',1900,-320,-800)]
off=[('Thu cũ đổi mới','Trợ giá đến','5 <i>triệu</i>'),('Sản phẩm Apple','Giảm đến','3 <i>triệu</i>'),('Điện thoại, tablet Android,<br>máy đọc sách','Giảm thêm đến','10%'),('Laptop Windows','Giảm thêm đến','2 <i>triệu</i>'),('Đồng hồ, phụ kiện','Giảm thêm đến','20%'),('Trả chậm 0% lãi suất','Trả trước','0Đ')]
READ={1:'apple',2:'dt'}  # dòng ưu đãi được tô sáng khi giọng đọc tới
sc=[]
def an(k,t,d=.45): return f'animation:{k} {d}s cubic-bezier(.2,.9,.25,1) {t:.2f}s both'
def add(name,cls,html): sc.append((*SCENES[name],cls,html))

t=SCENES['mo'][0]
add('mo','y',f'''<div class="mid"><h1 style="{an('up',t)}">Tan ca,<br>ghé Bình Hòa</h1><h2 style="{an('left',t+.5)}">Tụi em<br>tư vấn<br>tận tình!</h2><p class="s" style="{an('up',t+1)}">Dành cho anh chị công nhân gần nhà</p></div>''')
for i,(f,n,k,hook,w,x,y) in enumerate(ppl,1):
    t,e=SCENES[f'gt{i}']
    add(f'gt{i}','y',f'''<div class="hk" style="{an('up',t,.35)}">{hook}</div><div class="card" style="{an('left',t,.4)}"><div class="pic" style="background:url({f}.jpg) {x}px {y}px/{w}px auto;animation:zoom {e-t:.2f}s linear {t:.2f}s both"></div></div><div class="nm" style="{an('up',t+.2,.4)}"><b>{n}</b>{f"<em>{k}</em>" if k else ""}</div>''')
    add(f'tv{i}','t',scene(SCENES[f'tv{i}'][0],i,n,*TALK[i]))
t=SCENES['deal'][0]
add('deal','r0',f'''<div class="mid c"><h1 style="{an('up',t)}">Chào 2027</h1><h2 style="{an('pop',t+.3)}">Đón<br>Big Deal!</h2><div class="dt" style="{an('up',t+1)}">Duy nhất 30/12 - 03/01</div></div>''')
t=SCENES['bang'][0]
hl=lambda i:f'<div class="hl" style="animation:hl {dur(READ[i])+.2:.2f}s linear {SAY[READ[i]]-.1:.2f}s both"></div>' if i in READ else ''
add('bang','w','<div class="list">'+''.join(f'<div class="r" style="{an("up",t+.05+i*.12)}">{hl(i)}<p>{a}<small>{b}</small></p><b>{c}</b></div>' for i,(a,b,c) in enumerate(off))+f'<p class="nt" style="{an("up",t+.9)}">Mức giảm tùy sản phẩm và điều kiện chương trình.</p></div>')
t=SCENES['ket'][0]
add('ket','y','<div class="mid"><h1 style="%s">Tụi em chờ<br>anh chị nha!</h1><div class="row">'%an('up',t)+''.join(f'<div style="{an("pop",t+.2+i*.12)}"><div style="background:url({f}.jpg) {x*.3-25}px {y*.3}px/{w*.3}px auto"></div>{n}</div>' for i,(f,n,k,hook,w,x,y) in enumerate(ppl))+f'</div><div style="{an("up",SAY["dc"]-.2)}"><div class="ct" style="animation:pulse {dur("sdt")/3:.2f}s ease-in-out {SAY["sdt"]:.2f}s 3"><span>Ngã 3 Lộ Tẻ, Bình Hòa, An Giang</span><b>0769 307 575</b></div></div></div>')
css=''.join(f'@import "node_modules/@fontsource/be-vietnam-pro/{x}.css";' for x in('600','800','900','900-italic'))+'''
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:"Be Vietnam Pro";font-weight:600;color:#0b2170;background:#ffd800}
.top{position:absolute;z-index:9;top:0;left:0;right:0;height:190px;padding:74px 60px 0 20px;background:#000;display:flex;justify-content:space-between;color:#ffe600;font-size:42px;font-weight:800}
.logo{width:600px;height:104px;margin-top:-16px;background:url(2.webp) -4px -3px/1030px auto}
section{position:absolute;inset:190px 0 0;visibility:hidden}.y{background:#ffd800}.r0{background:#d3000d;color:#fff}.w{background:#fff}.t{background:#ffeb8a}
.mid{position:absolute;left:70px;right:70px;top:0;height:1500px;display:flex;flex-direction:column;justify-content:center}.c{text-align:center;align-items:center}
h1{font-size:112px;font-weight:900;line-height:1.16;letter-spacing:-3px}h2{font-size:196px;font-weight:900;font-style:italic;line-height:1.14;letter-spacing:-7px;color:#d3000d;margin:26px 0;white-space:nowrap}.r0 h2{color:#ffe600}.s{font-size:47px}
.dt{background:#fff;color:#d3000d;font-size:60px;font-weight:900;padding:22px 44px;border-radius:20px;margin-top:20px}
.card{position:absolute;left:90px;top:205px;width:900px;height:1010px;border-radius:36px;overflow:hidden}.card .pic{width:900px;height:1130px}
.nm{position:absolute;left:90px;width:900px;top:1120px;text-align:center}.nm b{display:inline-block;background:#d3000d;color:#fff;font-size:104px;font-weight:900;line-height:1.2;padding:8px 56px 14px;border-radius:26px}.nm em{display:block;font-style:normal;font-weight:900;font-size:66px;margin-top:16px}
.top small{display:block;font-size:26px;font-weight:600;color:#c9c9c9;text-align:right;margin-top:4px}.hk{position:absolute;left:40px;right:40px;top:62px;text-align:center;font-size:88px;font-weight:900;letter-spacing:-3px;line-height:1.2;white-space:nowrap}.hl{position:absolute;inset:10px -34px;border-radius:26px;background:#ffe600;z-index:-1}.list{position:absolute;left:70px;right:70px;top:80px}.r{position:relative;height:205px;display:flex;align-items:center;justify-content:space-between;border-bottom:3px solid #d9dded}.r p{font-size:45px;font-weight:800;line-height:1.24}.r small{display:block;font-size:36px;font-weight:600}.r b{font-size:116px;font-weight:900;color:#d3000d;letter-spacing:-4px;white-space:nowrap}.r i{font-style:normal;font-size:60px;letter-spacing:-1px;margin-left:-14px}.nt{font-size:32px;margin-top:28px}
.row{display:flex;justify-content:space-between;margin:56px 0;font-size:42px;font-weight:900;text-align:center}.row>div>div{width:215px;height:290px;border-radius:22px;border:7px solid #fff;margin-bottom:12px}
.ct{background:#0b2170;border-radius:30px;padding:40px 44px}.ct span{color:#ffe600;font-size:50px;font-weight:800;letter-spacing:-1px;white-space:nowrap}.ct b{display:block;color:#fff;font-size:124px;font-weight:900;letter-spacing:-4px;line-height:1.25;white-space:nowrap}
@keyframes up{from{opacity:0;transform:translateY(70px)}}@keyframes left{from{opacity:0;transform:translateX(260px)}}@keyframes pop{from{opacity:0;transform:scale(.6)}}@keyframes bob{50%{transform:translateY(-10px)}}@keyframes blink{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}@keyframes wave{0%,100%{transform:rotate(0)}50%{transform:rotate(-9deg)}}@keyframes hl{0%,100%{opacity:0}5%,95%{opacity:1}}@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.04)}}@keyframes inl{from{transform:translateX(-620px)}}@keyframes zoom{to{transform:scale(1.07)}}svg{position:absolute;left:0;top:0}svg *{transform-box:fill-box}.bb{text-wrap:balance;position:absolute;padding:30px 40px;border-radius:36px;font-size:50px;font-weight:800;line-height:1.28}.bb:after{content:"";position:absolute;bottom:-34px;border:18px solid transparent;border-top-color:inherit}.tag{position:absolute;left:790px;top:1312px;transform:translateX(-50%);background:#ffe600;color:#0b2170;font-size:62px;font-weight:900;line-height:1.2;padding:8px 40px 12px;border-radius:20px}.q{left:60px;top:90px;width:720px;background:#fff;border-color:#fff}.q:after{left:150px}.k{right:60px;top:340px;width:790px;background:#d3000d;border-color:#d3000d;color:#fff}.k:after{right:200px}.k small{display:block;font-size:34px;font-weight:600}'''+MOUTHS
h='<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><style>'+css+'</style><div class="top"><div class="logo"></div><div>Bình Hòa<small>Giọng đọc AI</small></div></div>'
for a,b,c,x in sc:h+=f'<section data-a="{a:.3f}" data-b="{b:.3f}" class="{c}">{x}</section>'
h+=f'<script>const END={END:.3f},A=document.getAnimations();A.forEach(a=>a.pause());function seek(t){{document.querySelectorAll("section").forEach(s=>s.style.visibility=t>=+s.dataset.a-1e-3&&t<+s.dataset.b-1e-3?"visible":"hidden");A.forEach(a=>a.currentTime=t*1000)}}</script></html>'
open('v.html','w').write(h)
