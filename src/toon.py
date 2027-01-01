"""Nhân vật hoạt hình và cảnh tư vấn (4 cảnh, mỗi nhân viên một cảnh)."""
import numpy as np

from timeline import SAY, SR, clip, dur


def mouth_css(key,rate=15):
    """Miệng mở theo độ to của câu đọc, 15 lần mỗi giây."""
    n=SR//rate; x=clip(key); x=np.pad(x,(0,-len(x)%n)).reshape(-1,n)
    e=np.sqrt((x**2).mean(1)); e=np.minimum(1,e/np.percentile(e,85))
    v=[.2,*(.2+1.1*e[1:-1]**.8),.2]
    return f'@keyframes m-{key}{{'+''.join(f'{100*i/(len(v)-1):.1f}%{{transform:scaleY({y:.2f})}}' for i,y in enumerate(v))+'}'


MOUTHS=''.join(mouth_css(k) for k in SAY if k[:3] in('hoi','dap'))


def person(T0,x,skin,shirt,collar,hair,front,key,arm,badge=''):
    m=f'<ellipse cx="0" cy="862" rx="24" ry="17" fill="#8c1f1f" style="transform-origin:center;animation:m-{key} {dur(key):.2f}s linear {SAY[key]:.2f}s both"/>'
    return f'''<g transform="translate({x} 0)"><g style="animation:bob 1.6s ease-in-out {T0:.2f}s 6">
{hair}<rect x="-38" y="880" width="76" height="100" rx="30" fill="{skin}"/><path d="M-190 1330V1080Q-190 975-80 955L0 1000L80 955Q190 975 190 1080V1330Z" fill="{shirt}"/><path d="M-80 950L0 1040L80 950L48 928L0 985L-48 928Z" fill="{collar}"/>{badge}
<circle cx="-100" cy="805" r="22" fill="{skin}"/><circle cx="100" cy="805" r="22" fill="{skin}"/><path d="M-100 770Q-100 670 0 670T100 770V815Q100 918 0 918T-100 815Z" fill="{skin}"/>
<g fill="#222" style="transform-origin:center;animation:blink 2.3s linear {T0:.2f}s 4"><circle cx="-40" cy="805" r="11"/><circle cx="40" cy="805" r="11"/></g>
<path d="M-58 775q18-12 36 0M22 775q18-12 36 0" stroke="#2b1a14" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="-66" cy="842" r="15" fill="#f08a70" opacity=".45"/><circle cx="66" cy="842" r="15" fill="#f08a70" opacity=".45"/>
<path d="M-30 855Q0 884 30 855" stroke="#8c1f1f" stroke-width="8" fill="none" stroke-linecap="round"/>{m}{front}{arm}</g></g>'''
H='#1d1512'
bang=f'<path d="M-108 790Q-118 645 0 645T108 790Q92 730 40 718Q-30 745-84 728Q-102 750-108 790Z" fill="{H}"/>'
arml=lambda c,s:f'<path d="M150 1070Q190 1190 110 1215" stroke="{c}" stroke-width="66" fill="none" stroke-linecap="round"/><circle cx="92" cy="1212" r="34" fill="{s}"/>'
phone='<g transform="rotate(-10)" ><rect x="-215" y="1010" width="96" height="180" rx="18" fill="#111"/><rect x="-207" y="1020" width="80" height="160" rx="10" fill="#5fc3f0"/><circle cx="-167" cy="1100" r="22" fill="#fff" opacity=".7"/></g>'
shelf=''.join(f'<rect x="0" y="{y}" width="1080" height="18" fill="#e2b93a"/>'+''.join(f'<rect x="{60+i*125}" y="{y-116}" width="62" height="116" rx="11" fill="#1f2a44"/><rect x="{66+i*125}" y="{y-109}" width="50" height="102" rx="6" fill="{["#7fd1f5","#ff9d9d","#b9e48b","#cfb4ff"][(i+y)%4]}"/>' for i in range(8)) for y in(790,1000))
counter='<rect y="1240" width="1080" height="46" fill="#fff"/><rect y="1286" width="1080" height="460" fill="#0b2170"/><rect y="1286" width="1080" height="22" fill="#081850"/><rect x="455" y="1205" width="120" height="36" rx="8" fill="#d3000d"/><rect x="590" y="1218" width="90" height="23" rx="6" fill="#222"/>'
bub=lambda c,a,x:f'<div style="position:absolute;inset:0;animation:pop .35s ease-out {a:.2f}s both"><div class="bb {c}">{x}</div></div>'

P=lambda d:f'<path d="{d}" fill="{H}"/>'
LOOK={
'Phong':('#f0c29f','',P("M-106 790Q-120 700 -84 672Q-70 600 20 612Q112 622 108 700L106 790Q98 742 82 716Q20 700 -40 722Q-88 716 -106 790Z")+'<path d="M-58 690Q-20 640 50 650M-30 704Q10 668 76 684" stroke="#4a3a34" stroke-width="6" fill="none" stroke-linecap="round"/>'),
'Khương':('#f2c8a8','',P("M-112 812Q-128 632 0 632T112 812L98 800Q98 772 92 762L60 748L40 764L12 750L-14 766L-42 750L-66 766L-92 758Q-98 772 -98 800Z")),
'Việt':('#f3cdb0','',P("M-106 790Q-126 690 -92 664Q-60 606 10 618Q34 622 40 640Q116 634 112 712L106 790Q100 740 78 714Q50 706 34 690Q-10 724 -78 716Q-98 740 -106 790Z")+'<path d="M-70 680Q-30 636 24 650M52 662Q84 664 94 696" stroke="#4a3a34" stroke-width="6" fill="none" stroke-linecap="round"/>'),
'Diễm':('#f6d3bb',P("M-112 790Q-122 640 0 640T112 790L108 860Q100 900 60 905H-60Q-100 900 -108 860Z"),P("M-108 800Q-120 645 0 645T108 800Q100 720 50 700Q58 740 40 752Q30 716 6 700Q-10 742 -30 750Q-32 716 -50 700Q-100 720 -108 800Z")+'<g fill="#fff" fill-opacity=".25" stroke="#3a2a25" stroke-width="7"><circle cx="-42" cy="806" r="37"/><circle cx="42" cy="806" r="37"/><path d="M-5 802Q0 796 5 802" fill="none"/></g><path d="M-28 854Q0 882 28 854" stroke="#d3202f" stroke-width="13" fill="none" stroke-linecap="round"/>')}
def scene(a,i,n,q,k):
    """HTML cảnh thứ i, bắt đầu ở giây a: khách hỏi q, nhân viên n trả lời k."""
    cust=i-1; tq,ta=f'hoi{i}',f'dap{i}'
    if cust in(0,2):
        c,cc=(('#3d74c7','#2c579b'),('#8a5fb0','#694488'))[cust//2]
        w=person(a,290,'#eebb95',c,cc,P("M-112 780Q-125 640 0 640T112 780L104 850H-104Z")+(P("M70 690Q190 700 160 860Q150 900 118 880Q130 780 80 760Z") if cust==0 else P("M-112 780Q-140 900 -104 930H104Q140 900 112 780Z")),bang,tq,arml(c,'#eebb95'))
    else:
        c,cc,h1,h2=(('#4a7f6d','#33594c','#e8912d','#c67414'),('#5b6b80','#404d5e','#3b7dd8','#2a5ea8'))[cust//2]
        w=person(a,290,'#dca27a',c,cc,'',P("M-106 790V745H106V790L94 750H-94Z")+f'<path d="M-112 745Q-108 632 0 632T112 745Z" fill="{h1}"/><path d="M-20 730H150Q165 762 130 762H-20Z" fill="{h2}"/>',tq,arml(c,'#dca27a'))
    skin,back,front=LOOK[n]
    st=person(a,790,skin,'#ffd200','#111',back,front,ta,f'<g style="transform-origin:right bottom;animation:wave 1.2s ease-in-out {SAY[ta]:.2f}s {max(1,round(dur(ta)/1.2))}"><path d="M-150 1070Q-215 1200-130 1170" stroke="#ffd200" stroke-width="66" fill="none" stroke-linecap="round"/>{phone}<circle cx="-120" cy="1165" r="34" fill="{skin}"/></g>','<rect x="50" y="1070" width="96" height="46" rx="8" fill="#fff"/><rect x="62" y="1082" width="72" height="8" fill="#111"/><rect x="62" y="1098" width="46" height="7" fill="#888"/>')
    return (f'<svg width="1080" height="1730">{shelf}<g style="animation:inl .4s ease-out {a:.2f}s both">{w}</g>{st}{counter}</svg><div class="tag">{n}</div>'+bub('q',SAY[tq]-.1,q)+bub('k',SAY[ta]-.1,k))
TALK={
1:('Em ơi, máy cũ đổi<br>máy mới được không?','Dạ được chị! Trợ giá<br>đến 5 triệu nha.<small>Tùy sản phẩm</small>'),
2:('Còn trả chậm<br>thì sao em?','Dạ anh ơi, 0% lãi suất,<br>trả trước 0Đ nha!<small>Tùy sản phẩm và điều kiện</small>'),
3:('Em ơi, laptop cho con<br>học có giảm không?','Dạ, laptop Windows giảm<br>thêm đến 2 triệu đó chị!<small>Tùy sản phẩm</small>'),
4:('Đồng hồ, tai nghe<br>có ưu đãi không em?','Dạ, đồng hồ, phụ kiện<br>giảm thêm đến 20% nha!<small>Tùy sản phẩm</small>')}
