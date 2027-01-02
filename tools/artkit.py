"""Набор для иллюстраций «Словолиста». Холст 800x800, на телефоне видна середина: x от 215 до 585.
Главное держать в x 225..500, y 400..715: выше стоит текст стиха, правее 495 (y 520..715) кнопки, ниже 735 меню.
Все фигуры: (x, y) точка опоры на земле, s высота в пикселях, flip=1 смотрит влево."""
import math,random
W=H=800
class C:  # состояние одного рисунка
  n=0;r=random.Random(1);defs=''
def R(a,b):return C.r.uniform(a,b)
def F(v):return f'{v:.1f}'.rstrip('0').rstrip('.')
def uid():C.n+=1;return f'a{C.n}'
def g(x,y,k,body,flip=0,rot=0,op=1):
  return f'<g transform="translate({F(x)} {F(y)}){f" rotate({F(rot)})" if rot else ""} scale({F(-k*100) if flip else F(k*100)}e-2 {F(k*100)}e-2)"'+(f' opacity="{op}"' if op!=1 else '')+f'>{body}</g>'
def P(d,f,x=''):return f'<path d="{d}" fill="{f}" {x}/>'
def L(d,c,w,x=''):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def O(x,y,r,f,x2=''):return f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{f}" {x2}/>'
def E(x,y,a,b,f,x2=''):return f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(a)}" ry="{F(b)}" fill="{f}" {x2}/>'
def B(x,y,w,h,f,x2=''):return f'<rect x="{F(x)}" y="{F(y)}" width="{F(w)}" height="{F(h)}" fill="{f}" {x2}/>'
def mix(a,b,t):
  p=lambda s:[int(s[i:i+2],16) for i in(1,3,5)];return '#'+''.join(f'{round(u+(v-u)*t):02x}' for u,v in zip(p(a),p(b)))
dark=lambda c,t=.3:mix(c,'#000000',t)
light=lambda c,t=.3:mix(c,'#ffffff',t)
# ---- небо и свет
def sky(*c):  # цвета сверху вниз
  i=uid();return f'<defs><linearGradient id="{i}" x2="0" y2="1">'+''.join(f'<stop offset="{F(.85*k/(len(c)-1))}" stop-color="{x}"/>' for k,x in enumerate(c))+f'</linearGradient></defs><rect width="800" height="800" fill="url(#{i})"/>'
def glow(x,y,r,c,op=.6):
  i=uid();return f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+O(x,y,r,f'url(#{i})')
def sun(x,y,r=36,c='#ffe3a6'):return glow(x,y,r*4.5,c,.55)+O(x,y,r,c)
def moon(x,y,r=28,c='#fdf0cf'):return glow(x,y,r*4,c,.35)+P(f'M{x+r*.2} {y-r}a{r} {r} 0 1 0 {r*.8} {r*1.3}a{r*.87} {r*.87} 0 0 1 {-r*.8} {-r*1.3}Z',c)
def stars(n=120,y=470,c='#fff'):return ''.join(O(R(0,W),R(0,y),R(.5,1.8),c,f'opacity="{R(.3,.95):.2f}"') for _ in range(n))
def star(x,y,r,c='#fff6d8'):
  return glow(x,y,r*5,c,.5)+P('M'+'L'.join(f'{F(x+math.cos(a*math.pi/4)*(r if a%2==0 else r*.22))} {F(y+math.sin(a*math.pi/4)*(r if a%2==0 else r*.22))}' for a in range(8))+'Z',c)
def rays(x,y,n=9,r=700,c='#fff1c4',op=.13,a0=0,a1=360,w=5):
  o=''
  for k in range(n):
    a=math.radians(a0+(a1-a0)*k/(n if a1-a0>=360 else max(1,n-1)));d=math.radians(w)
    o+=f'M{F(x)} {F(y)}L{F(x+r*math.cos(a-d))} {F(y+r*math.sin(a-d))}L{F(x+r*math.cos(a+d))} {F(y+r*math.sin(a+d))}Z'
  i=uid();return f'<defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{F(x)}" cy="{F(y)}" r="{F(r)}"><stop offset="0" stop-color="{c}" stop-opacity="{min(1,op*1.7):.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+P(o,f'url(#{i})')
def clouds(n=5,y0=380,y1=500,c='#fff',op=.2,size=1):
  o=''
  for _ in range(n):
    x,y,w=R(100,640),R(y0,y1),R(80,190)*size;o+=f'M{F(x)} {F(y)}q{F(w*.2)} -15 {F(w*.45)} -6q{F(w*.25)} -13 {F(w*.55)} 6z'
  return P(o,c,f'opacity="{op}"')
def storm(x,y,s=200,c='#2b2d47'):  # тяжёлая туча
  return ''.join(E(x+dx*s,y+dy*s,a*s,b*s,c) for dx,dy,a,b in[(-.7,.02,.42,.17),(-.3,-.1,.42,.25),(.15,-.14,.46,.28),(.6,-.02,.45,.2),(0,.08,.85,.15)])
def rain(n=110,y0=300,y1=720,c='#cfe0ff',op=.35):
  d=''
  for _ in range(n):x,y,l=R(0,W),R(y0,y1),R(14,34);d+=f'M{F(x)} {F(y)}l{F(-l*.25)} {F(l)}'
  return L(d,c,1.4,f'opacity="{op}"')
def bolt(x,y,s,c='#fff3c0'):return glow(x,y+s/2,s*.8,c,.35)+g(x,y,s/100,P('M6 0L-14 46H0L-10 100L22 34H6L18 0Z',c))
def rainbow(x,y,r,w=9,op=.75):
  return ''.join(f'<path d="M{x-r+k*w} {y}a{r-k*w} {r-k*w} 0 0 1 {2*(r-k*w)} 0" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>' for k,c in enumerate(['#e8604c','#f09a4a','#f6d365','#7fbf7a','#5aa7d6','#7d6fc4']))
# ---- земля и вода
def hills(y,a,c,step=140):
  d=f'M-20 {H}';px,py=-20,y+R(-a,a);d+=f'V{F(py)}';x=step*.6
  while x<W+step*2:ny=y+R(-a,a);d+=f'Q{F(px)} {F(py)} {F((px+x)/2)} {F((py+ny)/2)}';px,py=x,ny;x+=step
  return P(d+f'V{H}Z',c)
def ground(y,c):return P(f'M0 {y}Q200 {y-10} 400 {y}T800 {y-4}V800H0Z',c)
def peak(x,y,w,h,c,li=None,snow=None):
  li=li or light(c,.18)
  o=P(f'M{x-w} {y}L{x-w*.42} {y-h*.5}L{x} {y-h}L{x+w*.44} {y-h*.46}L{x+w} {y}Z',c)+P(f'M{x-w} {y}L{x-w*.42} {y-h*.5}L{x} {y-h}L{x-w*.08} {y-h*.55}L{x-w*.2} {y}Z',li)
  if snow:o+=P(f'M{x} {y-h}l{-w*.2} {h*.24}l{w*.11} {-h*.03}l{w*.07} {h*.08}l{w*.1} {-h*.1}l{w*.1} {h*.03}Z',snow)
  return o
def range_(y,h,c,n=6,li=None,snow=None):
  return ''.join(peak(800/n*i+R(-30,30),y+30,(hh+30)*R(.9,1.2),hh+30,c,li,snow) for i in range(n+1) for hh in[h*R(.62,1)])
def water(y,c,x=None,gl='#fff',n=16,h=None):  # x: дорожка света
  o=B(0,y,W,(h or H-y),c)
  if x is not None:
    for i in range(n):w=R(16,74)*(1+i*.06);o+=B(x-w/2+R(-14,14),y+5+i*9,w,2.6,gl,f'rx="1.3" opacity="{max(.08,.7-i*.036):.2f}"')
  return o
def waves(y,c,a=12,step=70,foam=None):
  d=f'M-40 {H}V{y}'
  x=-40
  while x<W+step:d+=f'q{step*.3} {-a} {step*.55} {-a*.2}q{step*.2} {a*.9} {step*.45} {a*.2}';x+=step
  o=P(d+f'V{H}Z',c)
  if foam:o+=L(d[d.index('V')+len(str(y))+1:] and f'M-40 {y}'+d[d.index('q'):],foam,2,'opacity=".55"')
  return o
def river(x,y0,y1,w0,w1,c,bend=60):return P(f'M{x-w0} {y0}C{x+bend} {y0+(y1-y0)*.35} {x-bend-w1} {y0+(y1-y0)*.6} {x-w1} {y1}H{x+w1}C{x-bend+w1} {y0+(y1-y0)*.6} {x+bend+w0*2} {y0+(y1-y0)*.35} {x+w0} {y0}Z',c)
def road(x,y0,y1,w1,c,bend=50):return river(x,y0,y1,2,w1,c,bend)
def rocks(x,y,s,c,n=5):return ''.join(P(f'M{F(a-w)} {y}l{F(w*.3)} {F(-h*.8)}l{F(w*.6)} {F(-h*.2)}l{F(w*.7)} {F(h*.45)}l{F(w*.4)} {F(h*.55)}Z',c if i%2 else light(c,.08)) for i in range(n) for a,w,h in[(x+R(-s,s),R(.15,.35)*s,R(.2,.5)*s)])
# ---- растения
def palm(x,y,s,c='#1d1420'):
  return g(x,y,s/100,L('M0 0Q-7 -50 5 -88',c,6)+L('M5 -88q-24 -18 -40 8M5 -88q-14 -30 -34 -16M5 -88q24 -20 40 6M5 -88q14 -30 34 -16M5 -88q-4 13 -17 24M5 -88q8 10 20 22',c,4.6))
def tree(x,y,s,c='#2c5138',trunk='#3a241c',fruit=None):
  o=L('M0 2C2 -20 -2 -30 0 -48M0 -30Q-12 -40 -18 -50M0 -34Q12 -42 16 -54',trunk,6)
  for a,b,r in[(-20,-56,17),(18,-58,18),(-8,-74,20),(12,-78,17),(0,-58,20),(-28,-66,12),(30,-68,12)]:o+=O(a,b,r,c)
  for a,b,r in[(-12,-80,12),(-24,-62,9),(6,-70,10)]:o+=O(a,b,r,light(c,.13))
  if fruit:o+=''.join(O(a,b,2.6,fruit) for a,b in[(-20,-52),(-6,-62),(10,-54),(22,-64),(-14,-76),(6,-80),(28,-58),(-30,-66)])
  return g(x,y,s/100,o)
def olive(x,y,s,c='#5c6b4a',trunk='#3b2a22'):
  return g(x,y,s/100,P('M-9 0Q-3 -18 -12 -34L-4 -30L0 -46L5 -28L16 -40Q5 -20 11 0Z',trunk)+''.join(E(a,b,r,r*.7,k) for a,b,r,k in[(-20,-48,20,c),(20,-52,22,c),(0,-64,24,c),(-10,-70,13,light(c,.14)),(16,-60,10,light(c,.14))]))
def cypress(x,y,s,c='#1d2a26'):return g(x,y,s/100,P('M0 0C-20 -28 -8 -82 0 -100C8 -82 20 -28 0 0Z',c)+P('M0 -3C-17 -28 -7 -80 0 -100Z',light(c,.13)))
def bush(x,y,s,c):return ''.join(O(x+a*s,y-b*s,r*s,k) for a,b,r,k in[(-.4,.2,.28,c),(.4,.2,.3,c),(0,.35,.38,c),(-.12,.42,.2,light(c,.12))])
def grass(y,c,n=170,h=(12,30),x0=0,x1=W):
  d=''
  for _ in range(n):x,k=R(x0,x1),R(*h);d+=f'M{F(x)} {y}q{F(R(-4,4))} {F(-k*.6)} {F(R(-9,9))} {F(-k)}'
  return L(d,c,2)
def wheat(y,c='#d8a548',n=150,h=(50,100),x0=0,x1=W):
  o=''
  for i in range(n):
    x,k,l=R(x0,x1),R(*h),R(-9,9);q=c if i%3 else dark(c,.25);o+=L(f'M{F(x)} {y}q0 {F(-k/2)} {F(l)} {F(-k)}',dark(q,.2),2)+E(x+l,y-k-6,3.2,10,q,f'transform="rotate({F(l*2)} {F(x+l)} {F(y-k)})"')
  return o
def flowers(y,cs,n=40,x0=0,x1=W,h=(8,26)):
  o=''
  for i in range(n):x,k=R(x0,x1),R(*h);o+=L(f'M{F(x)} {y}v{F(-k)}','#33502f',1.6)+O(x,y-k,R(2.2,4),cs[i%len(cs)])
  return o
# ---- люди: без лиц, силуэт и складки
SKIN='#c98f68'
def person(x,y,s,robe='#7d3b34',scarf='#e9d7b5',pose='stand',flip=0,skin=SKIN,staff='#2b1a12',belt=None,op=1):
  """pose: stand walk staff raise pray kneel bow sit point hold carry sleep"""
  belt=belt or dark(robe,.35);sh=dark(robe,.22);o=''
  def head(a,b,k=1):
    return O(a,b,8.2*k,skin)+(g(a,b,k,P('M-9.500 3Q-11.500 -12 0 -12Q11 -12 9 1Q7 -5 2 -6.500Q-4 -6 -5 4Q-6 14 -12 18Q-11 10 -9.500 3Z',scarf)) if scarf else P(f'M{a-8.6} {b+1}a8.800 8.800 0 0 1 17 -3q-6 -3 -9 -3q-5 1 -8 6z','#2a1a14'))
  body='M-16 0C-17 -30 -13 -60 -9 -75Q0 -83 9 -75C13 -60 17 -30 17 0Q0 4 -16 0Z';fold='M3 -78Q9 -76 9 -75C13 -60 17 -30 17 0Q10 2 4 2Q8 -40 3 -78Z'
  arm=lambda d,w=7:L(d,light(robe,.07),w)
  if pose in('stand','staff','raise','pray','point','hold','carry'):
    o=P(body,robe)+P(fold,sh)+B(-13,-48,26.500,4,belt)
    if pose=='carry':o=P('M-30 -84L-6 -92L-2 -56L-24 -46Z','#6b4a2c')+L('M-31 -80L-3 -88M-29 -68L-3 -77M-26 -56L-3 -65','#3d2817',2)+o
    if pose=='raise':o+=arm('M-7 -70Q-18 -80 -21 -100')+arm('M7 -70Q18 -80 21 -100')+O(-21,-103,3.4,skin)+O(21,-103,3.4,skin)
    elif pose=='staff':o+=L('M21 3V-98',staff,3)+arm('M6 -68Q14 -58 20 -60')+O(21,-61,3.4,skin)
    elif pose=='point':o+=arm('M6 -69Q18 -70 31 -76')+O(34,-77,3.3,skin)
    elif pose=='pray':o+=arm('M6 -66Q12 -54 14 -64')+O(15,-67,3.6,skin)
    elif pose=='hold':o+=arm('M6 -68Q12 -56 20 -56')+O(22,-56,3.3,skin)
    else:o+=arm('M7 -70Q13 -56 10 -42')+O(10,-39,3.2,skin)
    o+=head(1,-87)
  elif pose=='walk':
    o=P('M-20 0C-17 -30 -10 -58 -5 -75Q3 -82 11 -74C14 -56 15 -32 20 0Q10 3 6 -3Q0 4 -20 0Z',robe)+P('M6 -78Q12 -76 11 -74C14 -56 15 -32 20 0Q10 3 6 -3Q9 -40 6 -78Z',sh)+B(-10,-47,24,4,belt)
    o+=L('M27 3L22 -92',staff,3)+arm('M8 -68Q16 -56 23 -60')+O(24,-61,3.4,skin)+head(5,-87)
  elif pose=='kneel':
    o=P('M-27 0Q-29 -13 -11 -17Q-10 -40 -4 -52Q4 -59 11 -51Q15 -28 17 0Z',robe)+P('M5 -56Q11 -53 11 -51Q15 -28 17 0H6Q11 -30 5 -56Z',sh)+arm('M7 -45Q15 -38 22 -47')+O(23,-50,3.5,skin)+head(4,-64)
  elif pose=='bow':
    o=P('M-34 0Q-38 -22 -16 -26Q6 -26 20 -8L30 -2V0Z',robe)+P('M-34 0Q-20 -12 20 -8L30 -2V0Z',sh)+head(25,-8,.95)
  elif pose=='sit':
    o=P('M-18 0Q-20 -12 -11 -16Q-11 -38 -6 -50Q2 -57 9 -50Q12 -34 12 -20Q28 -20 29 -4L30 0Z',robe)+P('M3 -54Q9 -52 9 -50Q12 -34 12 -20Q28 -20 29 -4L30 0H8Q8 -30 3 -54Z',sh)+arm('M5 -44Q13 -32 21 -26')+O(23,-25,3.3,skin)+head(2,-62)
  elif pose=='sleep':
    o=P('M-48 0Q-50 -14 -30 -15Q0 -22 22 -13Q36 -10 36 0Z',robe)+P('M-48 0Q-20 -8 36 -4V0Z',sh)+O(40,-8,8,skin)+P('M33 -12Q40 -22 49 -11Q46 -5 40 -13Q36 -13 33 -12Z',scarf or '#2a1a14')
  return g(x,y,s/100,o,flip,0,op)
def baby(x,y,s,c='#efe2c6'):return g(x,y,s/100,P('M-40 0Q-46 -30 0 -32Q30 -32 34 -14Q34 0 20 0Z',c)+L('M-26 -26L-8 -1M-6 -31L12 -1',dark(c,.15),4)+O(30,-20,15,SKIN))
def crowd(x0,x1,y,s,n=9,cs=('#6d3a38','#3e4a68','#7a6236','#4b5b45','#5c3d5e'),pose='stand',flip=0):
  return ''.join(person(x0+(x1-x0)*i/max(1,n-1)+R(-4,4),y+R(-5,5),s*R(.88,1.06),cs[i%len(cs)],['#e6d3b0','#cdb48c','#d9c7c0','#b7a68c'][i%4],pose,flip) for i in range(n))
def angel(x,y,s,c='#fff3d2',flip=0):
  return glow(x,y-s*.55,s*1.1,'#ffeebb',.55)+g(x,y,s/100,P('M-6 -72C-40 -110 -58 -70 -46 -22C-34 -36 -20 -44 -8 -48Z',light(c,.4),'opacity=".9"')+P('M6 -72C40 -110 58 -70 46 -22C34 -36 20 -44 8 -48Z',light(c,.4),'opacity=".9"')+P('M-15 0C-15 -30 -12 -60 -8 -75Q0 -82 8 -75C12 -60 15 -30 15 0Z',c)+P('M2 -78Q8 -76 8 -75C12 -60 15 -30 15 0H5Q8 -40 2 -78Z',dark(c,.1))+O(0,-87,8,'#e8c39a')+P('M-8.500 -86a8.500 8.500 0 0 1 17 0q-3 -5 -8.500 -5t-8.500 5z','#c99a52'),flip)
# ---- животные, смотрят вправо
def sheep(x,y,s,c='#efe6d6',flip=0,face='#3a2a26'):
  return g(x,y,s/100,L('M-22 -20V0M-10 -20V0M14 -20V0M25 -20V0',face,7)+''.join(O(a,b,r,c) for a,b,r in[(-26,-42,18),(-8,-52,20),(12,-52,20),(27,-42,17),(-14,-32,18),(12,-32,19)])+''.join(O(a,b,r,light(c,.4)) for a,b,r in[(-10,-58,10),(10,-58,9),(-26,-48,8)])+E(44,-50,13,9,face,'transform="rotate(28 44 -50)"')+E(33,-58,8,4,face,'transform="rotate(-20 33 -58)"')+O(34,-60,8,c),flip)
def ram(x,y,s,c='#d9cbb2',flip=0):return g(x,y,s/100,L('M-22 -22V0M-10 -22V0M14 -22V0M25 -22V0','#3a2a26',7)+E(0,-40,36,20,c)+O(28,-52,14,c)+E(43,-58,13,9,'#5a4236','transform="rotate(30 43 -58)"')+L('M36 -68q-18 -8 -20 8q2 14 14 8','#8a6a42',6),flip)
def camel(x,y,s,c='#a9744a',flip=0,load=None):
  d=dark(c,.22);o=L('M-22 -45L-25 0M20 -45L17 0',d,6)+L('M-28 -45L-32 0M27 -45L27 0',c,6.5)+P('M-38 -48Q-38 -66 -20 -66Q-8 -98 8 -67Q26 -66 34 -56L30 -38Q0 -34 -30 -38Q-38 -40 -38 -48Z',c)+L('M29 -52Q48 -44 48 -84',c,10)+P('M42 -86Q46 -95 56 -91L68 -86Q70 -80 62 -79L48 -78Z',c)+L('M46 -90l-2 -6',c,3)+L('M-38 -56Q-44 -46 -42 -36',d,3)
  if load:o+=P('M-24 -68Q-6 -78 14 -68L18 -42Q-4 -36 -26 -42Z',load)+P('M-26 -54L18 -54L18 -48L-26 -48Z',light(load,.35))
  return g(x,y,s/100,o,flip)
def donkey(x,y,s,c='#7b6a62',flip=0,load=None):
  d=dark(c,.22);o=L('M-22 -34L-24 0M20 -34L18 0',d,7)+L('M-29 -34L-31 0M27 -34L28 0',c,7)+P('M-36 -44Q-34 -62 -12 -60Q14 -56 30 -64L34 -40Q0 -28 -32 -34Z',c)+P('M24 -58L38 -86L52 -82L66 -66Q66 -58 58 -59L46 -66L36 -44Z',c)+P('M40 -84L34 -104L44 -98L47 -83Z',c)+L('M-36 -50Q-44 -40 -41 -24',d,3)
  if load:o+=P('M-20 -62Q-2 -72 14 -61L18 -38Q-2 -32 -22 -38Z',load)
  return g(x,y,s/100,o,flip)
def ox(x,y,s,c='#6e4530',flip=0):
  d=dark(c,.22);return g(x,y,s/100,L('M-26 -34V0M22 -34V0',d,8)+L('M-36 -34V0M32 -34V0',c,8.500)+P('M-46 -56Q-44 -74 -18 -72Q12 -82 34 -72L46 -56Q44 -34 30 -32Q-10 -24 -40 -34Z',c)+P('M36 -72L58 -76Q72 -66 72 -52Q64 -46 56 -52L42 -52Z',c)+L('M52 -76Q50 -90 62 -92M58 -75Q66 -84 74 -80','#eadfc8',4)+L('M-46 -60Q-54 -46 -50 -26',d,3),flip)
def lion(x,y,s,c='#c08a45',flip=0):
  m='#7d4a22';return g(x,y,s/100,L('M-26 -30L-30 0M18 -30L18 0',dark(c,.22),9)+L('M-34 -30L-40 0M28 -30L31 0',c,9)+P('M-46 -46Q-40 -62 -14 -58L24 -62L34 -34Q-10 -22 -42 -30Z',c)+L('M-45 -46Q-62 -44 -60 -64',c,4)+O(-60,-67,5,m)+O(36,-60,24,m)+O(42,-60,14,c)+E(52,-56,9,7,light(c,.15))+O(57,-58,2.600,'#3a1f12'),flip)
def bird(x,y,s,c='#fff',flip=0):return g(x,y,s/100,P('M-50 6Q-20 -4 -6 4Q-30 -40 -44 -52Q-4 -44 14 -4Q18 -34 40 -52Q38 -20 26 2Q40 0 50 8Q40 10 34 14Q10 26 -14 16Q-34 18 -50 6Z',c),flip)
def dove(x,y,s,flip=0,twig=1):return bird(x,y,s,'#ffffff',flip)+(g(x,y,s/100,L('M50 9q12 6 22 2','#4c7a45',3)+E(62,6,6,3,'#5f9a54')+E(70,14,6,3,'#5f9a54'),flip) if twig else '')
def birds(x,y,n,s=26,c='#2a2036'):
  d=''
  for _ in range(n):a,b,k=x+R(-90,90),y+R(-45,45),s*R(.6,1.1)/2;d+=f'M{F(a-k)} {F(b-k*.4)}q{F(k*.6)} {F(-k*.3)} {F(k)} {F(k*.4)}q{F(k*.4)} {F(-k*.7)} {F(k)} {F(-k*.4)}'
  return L(d,c,2.4)
def fish(x,y,s,c='#f0c78a',flip=0,rot=0):return g(x,y,s/100,P('M-26 0Q0 -30 42 0Q0 30 -26 0L-50 -20Q-42 0 -50 20Z',c)+O(26,-4,3,'#20303e')+L('M8 -12Q14 0 8 12',dark(c,.25),2.500),flip,rot)
def whale(x,y,s,c='#31506b',flip=0):return g(x,y,s/100,P('M-60 -10Q-40 -52 20 -46Q66 -40 70 -6Q50 14 0 12Q-40 12 -60 -10L-78 -34Q-92 -30 -98 -44Q-82 -46 -76 -38Q-74 -52 -60 -54Q-60 -38 -70 -30Z',c)+P('M70 -6Q50 14 0 12Q-30 12 -46 2Q20 8 70 -6Z',light(c,.45))+O(52,-16,3,'#fff'),flip)
def snake(x,y,s,c='#7fa04a'):return g(x,y,s/100,L('M-40 0Q-20 -22 0 -4T36 -12Q46 -22 34 -34Q22 -42 28 -56',c,8)+E(32,-62,9,6,c,'transform="rotate(-20 32 -62)"')+O(35,-64,1.500,'#1b1b12')+L('M40 -64l9 -3m-4 1l5 3','#d8433a',1.500))
# ---- дома и вещи
def tent(x,y,s,c='#c98a55',flip=0):return g(x,y,s/100,P('M-90 0L-14 -86L70 -76L130 0Z',dark(c,.55))+P('M-90 0L-14 -86L18 0Z',c)+P('M-34 0L-14 -86L-2 0Z','#1d0f10')+L('M-14 -86L-14 -96M70 -76L74 -88',dark(c,.6),4)+L('M-40 -57L-14 -86L70 -76',light(c,.25),2.500),flip)
def house(x,y,w,h,c='#c9a77c',lit=None,dome=0):
  o=B(x,y-h,w,h,c)+B(x+w*.62,y-h,w*.38,h,dark(c,.15))+B(x-3,y-h-6,w+6,7,light(c,.12))
  if dome:o+=P(f'M{F(x+w*.2)} {F(y-h-5)}a{F(w*.3)} {F(w*.3)} 0 0 1 {F(w*.6)} 0Z',light(c,.12))
  if lit:o+=P(f'M{F(x+w*.24)} {F(y-h*.45)}v{F(-h*.16)}a{F(w*.09)} {F(w*.09)} 0 0 1 {F(w*.18)} 0v{F(h*.16)}Z',lit)
  return o
def city(x0,x1,y,c='#b98f63',h=(40,95),lit='#ffd27a'):
  o='';x=x0
  while x<x1:w=R(34,60);k=R(*h);o+=house(x,y,w,k,mix(c,'#000000' if R(0,1)>.5 else '#ffffff',R(0,.12)),lit if R(0,1)>.3 else None,R(0,1)>.68);x+=w+R(-4,3)
  return o
def wall(x0,x1,y,h,c='#b08a60'):
  o=B(x0,y-h,x1-x0,h,c);x=x0
  while x<x1:o+=B(x,y-h-12,14,13,c);x+=24
  for r in range(1,int(h/16)):o+=''.join(B(x0+k*34+(r%2)*17,y-h+r*16,22,2,dark(c,.18)) for k in range(int((x1-x0-20)/34)))
  return o
def ziggurat(x,y,w,n=6,c='#b0794c',step=34):
  o=''
  for i in range(n):k=w*(1-i/(n+1.2));o+=B(x-k/2,y-step*(i+1),k,step+1,mix(c,'#ffffff',i*.04))+B(x+k*.16,y-step*(i+1),k*.34,step+1,dark(c,.2))+B(x-k/2-3,y-step*(i+1)-4,k+6,5,light(c,.2))
  return o+P(f'M{x-w*.07} {y}L{x-w*.02} {y-step*n}H{x+w*.02}L{x+w*.07} {y}Z',light(c,.28))
def pyramid(x,y,w,h,c='#d0a467'):return P(f'M{x-w} {y}L{x} {y-h}L{x+w} {y}Z',c)+P(f'M{x} {y-h}L{x+w} {y}H{x+w*.25}Z',dark(c,.28))
def altar(x,y,s,c='#8c7a6b',fire=1):
  o=''.join(B(a,b,w,16,k,'rx="4"') for a,b,w,k in[(-44,-16,30,c),(-13,-16,32,dark(c,.12)),(20,-16,26,c),(-38,-32,34,dark(c,.12)),(-3,-32,40,light(c,.08)),(-42,-48,28,light(c,.08)),(-13,-48,30,c),(18,-48,24,dark(c,.12))])
  return g(x,y,s/60,o)+(fire_(x,y-s*.78,s*.95) if fire else '')
def fire_(x,y,s):return glow(x,y-s*.4,s*1.7,'#ffb347',.6)+g(x,y,s/100,L('M-26 0L22 -10M-22 -10L26 0','#3b2216',8)+P('M-24 -4Q-34 -34 -12 -56Q-10 -42 -4 -44Q-8 -76 10 -100Q10 -74 22 -60Q34 -34 22 -4Z','#f0762b')+P('M-12 -4Q-18 -26 -4 -42Q0 -32 4 -36Q4 -52 10 -62Q20 -34 12 -4Z','#ffd15c'))
def smoke(x,y,h,c='#efe3d4',op=.35):return L(f'M{x} {y}q-16 {-h*.2} 2 {-h*.38}t0 {-h*.34}t6 {-h*.28}',c,12,f'opacity="{op}"')+L(f'M{x+5} {y}q14 {-h*.22} 0 {-h*.4}t4 {-h*.5}',c,6,f'opacity="{op}"')
def well(x,y,s):return g(x,y,s/100,E(0,-44,40,13,'#1c2532')+P('M-40 -44A40 13 0 0 0 40 -44V-8A40 13 0 0 1 -40 -8Z','#9c8672')+P('M-40 -44A40 13 0 0 0 40 -44L46 -46A46 17 0 0 1 -46 -46Z','#c2ab92')+L('M-26 -30v10M-4 -26v12M18 -28v10M-14 -14v10M8 -12v10','#6d5a4b',2)+L('M-34 -46V-100M34 -46V-100M-42 -98H42','#4a3020',5)+L('M0 -98V-52','#c7a878',2)+P('M-8 -58H8L6 -44H-6Z','#6b4629'))
def jar(x,y,s,c='#b0633d'):return g(x,y,s/100,P('M-16 -100H16L12 -84Q38 -66 32 -34Q26 -8 14 0H-14Q-26 -8 -32 -34Q-38 -66 -12 -84Z',c)+P('M6 -84H12Q38 -66 32 -34Q26 -8 14 0H4Q22 -30 6 -84Z',dark(c,.22))+L('M-31 -50Q0 -42 33 -50',light(c,.3),4))
def ark(x,y,s,c='#7a4e30',flip=0):
  o=P('M-150 -46Q-140 0 -100 6H96Q142 2 156 -52Q100 -34 0 -34T-150 -46Z',c)+P('M-118 -36H112L104 -78H-108Z',light(c,.1))+P('M-122 -78L-92 -104H90L116 -78Z',dark(c,.3))+L('M-136 -26Q0 -12 142 -30M-124 -10Q0 2 128 -12',dark(c,.28),3)
  o+=''.join(B(a,-68,16,16,'#ffd98a','rx="2"') for a in(-84,-44,-4,36,76));return g(x,y,s/110,o,flip)
def boat(x,y,s,sail='#f4e3c4',flip=0):return g(x,y,s/100,P('M4 -14V-96L56 -24Z',sail)+P('M0 -14V-82L-30 -24Z',dark(sail,.2))+P('M-46 -14H74Q66 10 44 12H-24Q-40 8 -46 -14Z','#4a2a1e')+P('M-46 -14H74L72 -8H-45Z','#8a5a3a'),flip)
def ladder(x0,y0,x1,y1,w0,w1,n=16,c='#ffe9b0'):
  o=L(f'M{x0-w0} {y0}L{x1-w1} {y1}M{x0+w0} {y0}L{x1+w1} {y1}',c,3)
  for i in range(1,n):t=1-(1-i/n)**1.5;w=w0+(w1-w0)*t;a=x0+(x1-x0)*t;b=y0+(y1-y0)*t;o+=L(f'M{F(a-w)} {F(b)}H{F(a+w)}',c,F(3-2*t))
  return o
def basket(x,y,s,c='#a87a45',fill=None):return g(x,y,s/60,(''.join(O(a,b,9,fill) for a,b in[(-20,-38),(-6,-44),(10,-43),(22,-37)]) if fill else '')+P('M-36 -36H36L26 0H-26Z',c)+L('M-34 -26H33M-31 -15H30M-18 -36L-14 0M0 -36V0M18 -36L14 0',dark(c,.28),2.500))
def scroll(x,y,s):return g(x,y,s/100,B(-60,-80,120,70,'#f1e2bd')+L('M-44 -64H40M-44 -52H44M-44 -40H30M-44 -28H42','#8a6b43',3)+''.join(B(a-6,-90,12,90,'#7a4e2c','rx="5"') for a in(-62,62)))
def crown(x,y,s,c='#f3c64f'):return g(x,y,s/60,P('M-40 0L-46 -42L-22 -20L0 -56L22 -20L46 -42L40 0Z',c)+B(-40,-6,80,10,dark(c,.2))+O(0,-58,5,'#e0584a')+O(-46,-44,4,'#5aa7d6')+O(46,-44,4,'#5aa7d6'))
def sword(x,y,s,rot=0,c='#e8edf5'):return g(x,y,s/100,P('M-5 -22L-4 -92L0 -100L4 -92L5 -22Z',c)+B(-16,-24,32,5,'#c99a3a')+B(-3,-20,6,20,'#6b3f22'),0,rot)
def cave(x,y,w,h,c='#7a6a62'):  # скала со входом
  return P(f'M{x-w} {y}Q{x-w*.95} {y-h*.7} {x-w*.45} {y-h*.9}Q{x} {y-h*1.12} {x+w*.5} {y-h*.82}Q{x+w*.96} {y-h*.6} {x+w} {y}Z',c)+P(f'M{x-w} {y}Q{x-w*.95} {y-h*.7} {x-w*.45} {y-h*.9}Q{x-w*.6} {y-h*.4} {x-w*.55} {y}Z',light(c,.12))+P(f'M{x-w*.3} {y}Q{x-w*.32} {y-h*.55} {x} {y-h*.58}Q{x+w*.32} {y-h*.55} {x+w*.3} {y}Z','#150e14')
def pot(x,y,s,c='#4a342c'):  # котёл над огнём
  return fire_(x,y,s*.55)+g(x,y,s/100,L('M-44 0L-4 -104M44 0L4 -104','#3a2418',5)+L('M0 -100V-74','#2a1a12',3)+P('M-30 -74H30Q34 -36 0 -34Q-34 -36 -30 -74Z',c)+E(0,-74,31,7,'#a8432c'))
def oak(x,y,s,c='#3d6b41',trunk='#3b2619'):  # большой раскидистый дуб
  return g(x,y,s/100,P('M-14 0Q-5 -14 -9 -34L-34 -54L-28 -58L-6 -44L-4 -64H4L6 -42L30 -58L36 -53L9 -32Q5 -14 14 0Z',trunk)+''.join(O(a,b,r,k) for a,b,r,k in[(-46,-62,20,c),(-24,-74,24,c),(4,-82,26,c),(30,-72,23,c),(50,-60,18,c),(-32,-84,15,light(c,.12)),(6,-92,16,light(c,.12)),(34,-82,12,light(c,.12))]))
def bucket_people_(x,y,s):return g(x,y,s/100,L('M0 0L34 -60','#6b4629',5)+P('M-14 8L4 -10L10 2L-6 16Z','#9aa0a8'))
def soil(x,y,w,c):return P(f'M{x-w} {y}Q{x-w*.5} {y-w*.55} {x} {y-w*.5}Q{x+w*.6} {y-w*.45} {x+w} {y}Z',c)
def christ(x,y,s,pose='stand',flip=0,op=1):  # Христос: светлая одежда, мягкий свет, без черт лица
  return glow(x,y-s*.6,s*.95,'#fff3cf',.55)+person(x,y,s,'#f6efe0','#5b3b27',pose,flip,belt='#b5493c',op=op)
def cross(x,y,s,c='#1a1016'):return P(f'M{F(x-s*.035)} {y}V{F(y-s)}H{F(x+s*.035)}V{y}Z',c)+P(f'M{F(x-s*.27)} {F(y-s*.76)}H{F(x+s*.27)}V{F(y-s*.69)}H{F(x-s*.27)}Z',c)
def net(x,y,s,c='#d9c7a0'):
  return g(x,y,s/100,P('M-50 0Q-30 -60 0 -70Q34 -58 52 0Q0 24 -50 0Z',c,'opacity=".25"')+L('M-50 0Q0 24 52 0M-44 -16Q0 8 47 -16M-36 -34Q0 -12 40 -34M-24 -52Q0 -38 27 -52M0 -70L-30 8M0 -70L-8 13M0 -70L14 12M0 -70L36 7M0 -70L-50 0M0 -70L52 0',c,1.800))
def lamp(x,y,s,lit=1):  # глиняный светильник
  return (glow(x+s*.5,y-s*.5,s*1.5,'#ffc766',.7) if lit else '')+g(x,y,s/100,P('M-46 -30Q-60 -44 -58 -22Q-56 -6 -38 -10Z','#8a4a2c')+P('M-44 -34Q0 -46 34 -36L62 -44Q66 -34 50 -22Q36 0 0 0T-44 -34Z','#b0633d')+E(0,-37,18,5,'#6d3820')+(P('M56 -46Q46 -64 60 -84Q72 -64 62 -46Z','#ffb13d')+P('M58 -48Q54 -58 60 -70Q66 -58 62 -48Z','#fff0b8') if lit else ''))
def hen(x,y,s,c='#c98a4a'):
  return g(x,y,s/100,P('M-60 0Q-74 -40 -40 -52Q-62 -70 -64 -86Q-34 -76 -14 -58Q14 -56 20 -84Q24 -100 40 -98Q54 -94 52 -78L62 -72L50 -68Q56 -30 40 0Z',c)+P('M-52 0Q-58 -34 -14 -42Q30 -40 34 0Z',light(c,.18))+P('M30 -98q2 -12 8 -4q6 -10 8 0q8 -4 5 8Z','#d8433a')+O(42,-84,2.800,'#1f140e')+''.join(O(a,-9,10,'#ffd86b')+O(a+7,-20,7,'#ffe08a')+P(f'M{a+13} -21l6 2l-6 2z','#e8863a')+O(a+9,-21,1.300,'#1f140e') for a in(-40,-14,12)))
def grapes(x,y,s,c='#6d3a7a'):return g(x,y,s/60,L('M0 -60V-44','#4a3020',4)+P('M0 -48Q-26 -64 -34 -44Q-20 -34 0 -44Q20 -34 34 -46Q24 -64 0 -48Z','#5f8a45')+''.join(O(a,b,8,c if (a+b)%3 else light(c,.15)) for a,b in[(-14,-38),(0,-38),(14,-38),(-8,-26),(7,-26),(-1,-14),(-15,-27),(15,-27),(-8,-14),(6,-13),(0,-3)]))
def vineyard(y,c='#4f7a3f',n=4,x0=0,x1=W,gr='#6d3a7a'):
  o=''
  for r in range(n):
    yy=y+r*22;k=.6+r*.18;x=x0+R(-10,10)
    while x<x1:o+=L(f'M{F(x)} {yy}v{F(-34*k)}','#4a3020',3)+bush(x,yy-26*k,30*k,mix(c,'#000000',.12*(n-r)/n))+(grapes(x+4,yy-4,17*k,gr) if R(0,1)>.45 else '');x+=52*k
  return o
def tomb(x,y,w,h,c='#8d8078',open_=1):  # гробница с круглым камнем
  o=P(f'M{x-w} {y}Q{x-w*.9} {y-h*.8} {x-w*.3} {y-h}Q{x+w*.5} {y-h*1.05} {x+w*.9} {y-h*.5}L{x+w} {y}Z',c)+P(f'M{x-w} {y}Q{x-w*.9} {y-h*.8} {x-w*.3} {y-h}Q{x-w*.6} {y-h*.5} {x-w*.55} {y}Z',light(c,.12))
  o+=(glow(x,y-h*.28,h*.8,'#fff0b8',.9) if open_ else '')+P(f'M{x-h*.24} {y}V{y-h*.36}A{h*.24} {h*.24} 0 0 1 {x+h*.24} {y-h*.36}V{y}Z','#fff3cc' if open_ else '#1b1418')
  sx=x+(h*.56 if open_ else 0);return o+O(sx,y-h*.3,h*.31,dark(c,.18))+O(sx,y-h*.3,h*.22,dark(c,.08))
def table(x,y,w,c='#7a4e2c',cloth='#efe3cc'):
  return B(x-w/2,y-34,w,9,c)+P(f'M{x-w*.46} {y-36}H{x+w*.46}L{x+w*.44} {y-14}Q{x} {y-8} {x-w*.44} {y-14}Z',cloth)+B(x-w*.42,y-20,7,20,dark(c,.2))+B(x+w*.42-7,y-20,7,20,dark(c,.2))
def bread(x,y,s,c='#d9a35e'):return E(x,y,s*.5,s*.24,c)+L(f'M{F(x-s*.2)} {F(y-s*.1)}l{F(s*.1)} {F(s*.14)}M{F(x)} {F(y-s*.14)}l{F(s*.1)} {F(s*.16)}',light(c,.4),1.600)
def cup(x,y,s,c='#d9b45a'):return g(x,y,s/60,P('M-18 -60H18Q18 -34 4 -30V-8H14V0H-14V-8H-4V-30Q-18 -34 -18 -60Z',c)+E(0,-60,18,4,'#7a1f33'))
def key(x,y,s,c='#f0c75a',rot=0):return g(x,y,s/100,f'<circle cx="0" cy="-80" r="15" fill="none" stroke="{c}" stroke-width="8"/>'+L('M0 -64V-6M0 -8H18M0 -24H14',c,8),0,rot)
def gate(x,y,w,h,c='#b08a60',inside='#ffe3a6'):  # городские ворота
  return B(x-w/2,y-h,w,h,c)+''.join(B(x-w/2+i*w/6,y-h-12,w/9,13,c) for i in range(6))+B(x-w/2-22,y-h*1.2,34,h*1.2,dark(c,.12))+B(x+w/2-12,y-h*1.2,34,h*1.2,dark(c,.12))+P(f'M{x-w*.24} {y}V{y-h*.42}A{w*.24} {w*.24} 0 0 1 {x+w*.24} {y-h*.42}V{y}Z',inside)
def branch(x,y,s,rot=0,c='#5f9150'):return g(x,y,s/100,L('M0 0Q4 -50 0 -100',c,4)+''.join(L(f'M{0} {-20-i*14}q{d*18} -4 {d*26} -20',c,4) for i in range(6) for d in(-1,1)),0,rot)
def lily(x,y,s,c='#fdf6ee'):return g(x,y,s/100,L('M0 0Q4 -40 0 -74','#4a7a40',4)+P('M0 -20Q-24 -30 -26 -52Q-8 -44 0 -20Z','#5a8f4c')+P('M0 -70Q-26 -76 -26 -100Q-12 -96 -6 -88Q-4 -102 0 -108Q4 -102 6 -88Q12 -96 26 -100Q26 -76 0 -70Z',c)+L('M0 -80V-96','#e8b04a',3))
def harp(x,y,s,c='#c9983f'):  # арфа, гусли
  return g(x,y,s/100,L('M-18 0Q-34 -50 -14 -96',c,8)+L('M-14 -96Q4 -72 22 -84T40 -74',c,7)+L('M-18 0Q20 -14 40 -74',dark(c,.2),9)+L(''.join(f'M{-14+i*9} {-84+(i%2)*2+i*2}L{-12+i*8.5:.0f} {-8-i*i*2.1:.0f}' for i in range(5)),'#fff2cc',1.6))
def anvil(x,y,s):return g(x,y,s/60,P('M-24 0L-18 -22H18L24 0Z','#5a3a26')+P('M-14 -22L-8 -34H-20L-20 -48H24Q40 -48 48 -44Q38 -32 16 -34H10L14 -22Z','#4a4f5c')+P('M-20 -48H24Q40 -48 48 -44L40 -42H-20Z','#8b92a2'))
def hammer(x,y,s,rot=0):return g(x,y,s/100,L('M0 0V-84','#6b4629',8)+B(-24,-100,48,24,'#7a808e','rx="3"'),0,rot)
def axe(x,y,s,rot=0):  # топор, лезвие влево
  return g(x,y,s/100,L('M0 0Q4 -50 0 -96','#7a4e2c',7)+P('M6 -94H-10Q-26 -98 -38 -108Q-46 -82 -36 -58Q-24 -70 -10 -72H6Z','#aab2c0')+P('M-38 -108Q-46 -82 -36 -58L-31 -62Q-38 -82 -32 -104Z','#eef2f8'),0,rot)
def chest(x,y,s,c='#8a5a30',fill='#ffd86b'):  # ларец с дарами
  return g(x,y,s/60,glow(0,-36,46,fill,.5)+P('M-28 -30L-34 -54H22L28 -30Z',dark(c,.35))+''.join(O(a,-31,6,fill) for a in(-18,-7,4,15))+B(-28,-30,56,30,c)+B(-28,-20,56,5,'#d9b45a')+B(-4,-24,9,12,'#f0cf70'))
def shepherd_staff(x,y,s,rot=0,c='#8a5f3a'):return g(x,y,s/100,L('M0 0V-84Q0 -100 12 -100T22 -86',c,5),0,rot)
def beam(x0,x1,y0,x2,x3,y1,c='#fff6d8',op=.35):  # столб света, вверху растворяется
  i=uid();return f'<defs><linearGradient id="{i}" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset=".55" stop-color="{c}" stop-opacity="{op}"/><stop offset="1" stop-color="{c}" stop-opacity="{op*.6:.2f}"/></linearGradient></defs>'+P(f'M{x0} {y0}H{x1}L{x3} {y1}H{x2}Z',f'url(#{i})')
def elephant(x,y,s,c='#7f7f8c',flip=0):
  d=dark(c,.22);return g(x,y,s/100,L('M-26 -34V-5M22 -34V-5',d,13)+L('M-42 -36V-6M36 -36V-6',c,14)+P('M-56 -48Q-56 -88 -14 -90Q12 -92 30 -84Q44 -98 62 -88Q76 -80 74 -60Q72 -44 62 -40L44 -34Q-10 -22 -48 -32Q-56 -38 -56 -48Z',c)+L('M68 -62Q80 -40 74 -20Q72 -8 82 -8',c,9)+P('M28 -82Q50 -88 52 -64Q50 -42 38 -40Q22 -54 28 -82Z',d)+L('M64 -46Q72 -38 82 -42','#f3ead6',4)+O(62,-70,2.4,'#1d1a22')+L('M-55 -64Q-64 -50 -60 -36',d,3),flip)
def gazelle(x,y,s,c='#c98f52',flip=0):  # бежит
  d=dark(c,.25);return g(x,y,s/100,L('M-22 -40L-44 -22L-56 -26M20 -42L42 -30L56 -34',d,5)+L('M-26 -40L-46 -10L-60 -8M24 -42L48 -20L62 -18',c,5)+P('M-36 -48Q-30 -60 -8 -58Q14 -60 28 -62L40 -86L52 -84Q46 -64 34 -44Q0 -32 -28 -38Z',c)+P('M38 -88Q46 -98 54 -92L68 -84Q66 -78 56 -79L42 -78Z',c)+L('M46 -94Q38 -108 44 -122M50 -94Q46 -108 54 -120','#3a2418',3)+P('M-28 -40Q0 -34 30 -46Q4 -44 -28 -40Z',light(c,.5))+L('M-36 -50l-8 -6',d,4),flip)
def bow(x,y,s,rot=0,c='#5a3218'):return g(x,y,s/100,L('M-14 -50L-26 0L-14 50','#f0e4c8',1.6)+L('M-14 -50Q-6 -44 2 -26Q10 0 2 26Q-6 44 -14 50',c,5)+L('M-26 0H34','#3a2418',2.6)+P('M44 0L32 -5V5Z','#c9d0da')+P('M-26 0l-8 -5h8l6 5l-6 5h-8Z','#d9c7a5'),0,rot)
def ship(x,y,s,sail='#f1e2c4',stripe='#b5493c',flip=0):  # торговый корабль с высоким носом
  return g(x,y,s/100,L('M2 -14V-112','#4a2f1e',4)+P('M-40 -100H44Q54 -66 42 -34H-38Q-26 -66 -40 -100Z',sail)+''.join(P(f'M{a} -100H{a+11}Q{a+20} -66 {a+10} -34H{a-1}Q{a+9} -66 {a} -100Z',stripe) for a in(-24,2,26))+L('M-44 -100H48','#4a2f1e',4)+P('M-78 -46Q-66 -40 -62 -18Q0 -8 62 -18Q68 -42 86 -52Q86 -14 62 8Q0 18 -56 8Q-78 -10 -78 -46Z','#6b3f26')+L('M-66 -10Q0 2 70 -12','#b07c4c',3.5)+''.join(L(f'M{a} 0l-12 18','#8a5f3a',2.6) for a in(-34,-14,6,26)),flip)
def lampstand(x,y,s):  # светильник на высокой подставке
  return g(x,y,s/100,P('M-20 0Q-16 -8 -4 -10V-74H4V-10Q16 -8 20 0Z','#a87a35')+P('M0 -10H4Q16 -8 20 0H6Z','#7d5722')+B(-7,-46,14,5,'#d9b45a')+P('M-20 -80H20L10 -72H-10Z','#d9b45a'))+lamp(x,y-s*.79,s*.3)
def soldier(x,y,s,flip=0,cloak='#9a2f2c'):  # римский воин с копьём
  return person(x,y,s,'#8a5a3a',None,'walk',flip,staff='#5a3a22')+g(x,y,s/100,P('M-22 -4Q-20 -50 -6 -78Q2 -82 8 -76Q2 -50 -2 -6Q-12 0 -22 -4Z',cloak)+P('M-4 -86Q-5 -98 5 -98Q15 -97 14 -86L10 -89H4L2 -78L-5 -80Z','#b9b3a4')+P('M-8 -90Q-8 -110 8 -106Q16 -104 15 -98Q4 -101 -2 -92Z','#b5392f')+P('M22 -92L18 -98L21 -112L26 -98Z','#d5dae2'),flip)
def milestone(x,y,s,c='#a59a8c'):return g(x,y,s/100,B(-22,-14,44,14,dark(c,.15))+P('M-16 -14V-92Q0 -104 16 -92V-14Z',c)+P('M5 -98Q12 -96 16 -92V-14H5Z',dark(c,.18))+L('M-16 -84Q0 -78 16 -84',light(c,.25),3))
def songbird(x,y,s,c='#d9793f',flip=0,belly='#f6dcb0',open_=0):  # птица на ветке, y у лап
  return g(x,y,s/100,L('M-4 0V-14M8 0V-14','#5a3a26',3)+P('M-30 -34L-76 -10L-70 -2L-22 -16Z',dark(c,.3))+P('M-36 -30Q-30 -58 2 -64Q8 -88 32 -84Q50 -78 46 -58Q46 -14 4 -10Q-26 -10 -36 -30Z',c)+P('M44 -62Q46 -16 6 -10Q4 -34 24 -50Q34 -54 44 -62Z',belly)+P('M-46 -22Q-30 -54 4 -50Q8 -26 -46 -22Z',dark(c,.3))+(P('M46 -76L66 -78L48 -68Z','#e8a33a')+P('M46 -66L62 -58L45 -60Z','#d98a2a') if open_ else P('M46 -74L64 -66L46 -61Z','#e8a33a'))+O(35,-72,3.4,'#1d1410'),flip)
def nest(x,y,s,c='#8a5f38',n=3):  # гнездо с птенцами, y низ гнезда
  r=C.r;o=''.join(g(a,-34,1,E(0,-6,12,16,'#b98a68')+O(0,-24,11,'#c99a74')+P('M-8 -30L-2 -50L4 -32Z','#f0a83a')+P('M2 -31L12 -47L10 -28Z','#f0a83a')+P('M-3 -33L3 -42L6 -31Z','#d8493a')+O(-6,-24,2,'#1d1410')) for a in [(k-(n-1)/2)*28 for k in range(n)])
  return g(x,y,s/100,E(0,-34,54,10,dark(c,.45))+o+P('M-60 -36Q0 -22 60 -36Q50 0 0 0T-60 -36Z',c)+L(''.join(f'M{F(a)} {F(-26+abs(a)*-.08+r.uniform(-4,14))}q{F(r.uniform(8,18))} {F(r.uniform(-2,8))} {F(r.uniform(20,32))} {F(r.uniform(-6,4))}' for a in range(-52,30,6)),light(c,.25),2)+L(''.join(f'M{F(a)} {F(-28+abs(a)*-.08+r.uniform(0,14))}q{F(r.uniform(8,14))} {F(r.uniform(2,8))} {F(r.uniform(16,24))} 0' for a in range(-48,28,8)),dark(c,.3),2))
def moth(x,y,s,c='#d9cbb0',rot=0):return g(x,y,s/100,P('M0 -6Q-40 -50 -52 -20Q-54 6 -4 6ZM0 -6Q40 -50 52 -20Q54 6 4 6Z',c)+P('M-3 4Q-34 8 -30 28Q-14 36 0 8ZM3 4Q34 8 30 28Q14 36 0 8Z',dark(c,.15))+E(0,4,5,18,dark(c,.5))+O(-28,-16,5,dark(c,.35))+O(28,-16,5,dark(c,.35)),0,rot)
def pylon(x,y,w,h,c='#d9b27a',inside='#3a2440'):  # ворота египетского дворца: две башни и проход
  t=lambda a,b:P(f'M{F(a)} {y}L{F(a+w*.045)} {F(y-h)}H{F(b-w*.045)}L{F(b)} {y}Z',c)+P(f'M{F(b-w*.12)} {y}L{F(b-w*.135)} {F(y-h)}H{F(b-w*.045)}L{F(b)} {y}Z',dark(c,.2))+B(a+w*.03,y-h-9,b-a-w*.06,10,light(c,.25))+B(a+w*.05,y-h*.8,b-a-w*.19,5,'#3f8a90')+B(a+w*.05,y-h*.74,b-a-w*.19,5,'#b5533c')
  return B(x-w*.14,y-h*.66,w*.28,h*.66,dark(c,.12))+B(x-w*.16,y-h*.7,w*.32,9,light(c,.25))+B(x-w*.085,y-h*.52,w*.17,h*.52,inside)+t(x-w*.5,x-w*.1)+t(x+w*.1,x+w*.5)+''.join(L(f'M{F(a)} {y}V{F(y-h*1.28)}','#6b4429',4)+P(f'M{F(a)} {F(y-h*1.28)}q14 -6 30 4q-14 8 -30 10Z',k) for a,k in[(x-w*.13,'#b5533c'),(x+w*.13,'#3f8a90')])
def torch(x,y,s,rot=0):  # факел, y низ рукояти
  a=math.radians(rot);return g(x,y,s/100,L('M0 0V-60','#5a3a22',8)+P('M-9 -58H9L6 -74H-6Z','#3a2418'),0,rot)+fire_(x+math.sin(a)*s*.68,y-math.cos(a)*s*.68,s*.5)
def bed(x,y,w,c='#7a4e2c',cloth='#e6d8bd'):  # низкая кровать, изголовье слева; лежать и сидеть на y-26
  return B(x-w/2,y-52,8,52,dark(c,.15))+B(x+w/2-8,y-34,8,34,dark(c,.15))+B(x-w/2,y-18,w,9,c)+P(f'M{x-w/2+8} {y-18}V{y-24}Q{x} {y-32} {x+w/2-8} {y-24}V{y-18}Z',cloth)+E(x-w/2+24,y-29,17,7,light(cloth,.4))
def matroll(x,y,s,rot=0,c='#c9a566'):  # свёрнутая постель, центр в x,y
  return g(x,y,s/100,B(-50,-13,100,26,c,'rx="12"')+E(50,0,7,13,dark(c,.25))+E(50,0,3,6,light(c,.2))+L('M-26 -13V13M22 -13V13','#7a4a2c',5)+L('M-44 -4H44M-44 5H44',dark(c,.18),1.6),0,rot)
def centurion(x,y,s,flip=0):  # сотник без оружия, шлем под рукой
  return g(x,y,s/100,P('M-24 0Q-22 -50 -8 -77Q0 -82 10 -76L16 0Z','#a5322e'),flip)+person(x,y,s,'#8f5f3c',None,'pray',flip,belt='#3a2418')+g(x,y,s/100,P('M-9 -76Q0 -70 10 -76L12 -50Q0 -44 -11 -50Z','#b9a27a')+L('M-9 -62Q0 -57 11 -62','#7d6844',2)+P('M-9 -77Q-24 -54 -23 -2L-10 0Q-12 -40 -4 -74Z','#a5322e')+P('M-25 -30Q-26 -46 -12 -46Q1 -46 1 -30L-3 -26H-21Z','#c4bda9')+P('M-31 -44Q-12 -66 7 -44L2 -41Q-12 -53 -26 -41Z','#c9413a'),flip)
def bricks(x,y,s,c='#b5653f',n=4):  # стопка кирпичей
  o='';w=s/n
  for r in range(3):
    for i in range(n-r):o+=B(x-s/2+i*w+r*w/2+1,y-(r+1)*w*.55+1,w-2,w*.55-2,mix(c,'#ffffff',R(0,.16)))
  return o
def booth(x,y,w,h,c1='#b5493c',c2='#efe0c0',wood='#6b4429'):  # навес с полосатой тканью
  o=B(x-w/2,y-h,6,h,wood)+B(x+w/2-6,y-h,6,h,dark(wood,.2));n=8;k=(w+24)/n
  return o+''.join(P(f'M{F(x-w/2+8+i*(w-16)/n)} {F(y-h-26)}H{F(x-w/2+8+(i+1)*(w-16)/n)}L{F(x-w/2-12+(i+1)*k)} {F(y-h+6)}a{F(k/2)} 9 0 0 1 {F(-k)} 0Z',c1 if i%2 else c2) for i in range(n))
def scales(x,y,s,c='#d9b45a'):  # весы
  return g(x,y,s/60,L('M0 0V-54M-24 -46Q0 -56 24 -46',c,3.5)+P('M-12 0H12L6 -7H-6Z',c)+L('M-24 -46L-33 -22M-24 -46L-15 -22M24 -46L15 -22M24 -46L33 -22',c,1.4)+P('M-35 -22H-13Q-24 -10 -35 -22ZM13 -22H35Q24 -10 13 -22Z',c))
def goat(x,y,s,c='#8a7a6c',flip=0):  # коза с рогами и бородкой
  d=dark(c,.25);return g(x,y,s/100,L('M-20 -30L-21 0M16 -30L15 0',d,6)+L('M-28 -32L-30 0M24 -32L26 0',c,6.5)+P('M-36 -46Q-34 -62 -10 -60Q12 -58 26 -64L34 -40Q20 -26 -6 -28Q-32 -28 -36 -46Z',c)+P('M20 -58L36 -84L50 -76L36 -40Z',c)+P('M32 -88Q44 -96 52 -86L66 -74Q66 -66 56 -67L40 -70Z',c)+P('M50 -68L56 -67L52 -50Z',light(c,.45))+L('M40 -90Q34 -108 18 -108M45 -91Q42 -112 26 -116','#e0d2b4',4)+P('M36 -84L20 -80L32 -74Z',d)+O(50,-80,2.2,'#1d1410')+L('M-35 -50l-9 -9',d,5)+P('M-32 -36Q0 -22 28 -38Q10 -24 -6 -24Q-26 -24 -32 -36Z',light(c,.3)),flip)
def hawk(x,y,s,c='#2c2420',flip=0,rot=0):  # хищная птица парит
  return g(x,y,s/100,P('M0 -8Q-14 -26 -40 -26L-74 -10L-62 -10L-68 -2L-54 -4L-56 4L-40 0Q-20 4 -8 8L-14 26L0 20L14 26L8 8Q20 4 40 0L56 4L54 -4L68 -2L62 -10L74 -10L40 -26Q14 -26 0 -8Z',c)+P('M-6 -6Q-6 -20 2 -20Q9 -19 12 -13L5 -12L5 -4Z',light(c,.18)),flip,rot)
def wolf(x,y,s,c='#3a3d4c',flip=0,eye='#f6d365'):  # волк крадётся, голова низко
  d=dark(c,.3);return g(x,y,s/100,L('M-24 -30L-30 -14L-26 0M24 -30L20 0',d,7)+L('M-34 -32L-42 -16L-38 0M32 -32L38 -16L36 0',c,7.5)+P('M-46 -44Q-40 -60 -12 -56Q12 -62 32 -60L50 -50L40 -30Q0 -26 -38 -28Q-48 -34 -46 -44Z',c)+P('M-42 -50Q-66 -50 -78 -22Q-60 -26 -42 -38Z',c)+P('M28 -62L44 -66L46 -80L56 -68L60 -76L64 -62L88 -48Q86 -40 74 -41L54 -40L40 -32Z',c)+P('M88 -48Q86 -40 74 -41L58 -42Z',light(c,.25))+P('M-10 -57Q12 -62 32 -60L44 -66L40 -54Q14 -54 -10 -57Z',light(c,.14))+O(66,-55,2.8,eye),flip)
def cradle(x,y,s,c='#8a5a34',cloth='#f0e6d0'):  # деревянная колыбель
  return g(x,y,s/100,P('M-46 -12Q0 10 46 -12L42 -18Q0 0 -42 -18Z',dark(c,.25))+P('M-50 -62L-38 -12H38L46 -46H-30L-36 -66Z',c)+P('M-42 -46Q-20 -62 0 -50Q24 -58 46 -46L44 -38Q0 -30 -42 -40Z',cloth)+P('M-50 -62L-38 -12H-28L-38 -68Z',light(c,.15))+L('M-34 -30H41M-30 -20H39',dark(c,.25),2.5))
def slab(x,y,w,c='#6a6272'):  # низкий плоский камень, y низ
  return P(f'M{F(x-w/2)} {F(y)}L{F(x-w*.44)} {F(y-w*.26)}H{F(x+w*.42)}L{F(x+w/2)} {F(y)}Z',c)+P(f'M{F(x-w*.44)} {F(y-w*.26)}L{F(x-w*.3)} {F(y-w*.38)}H{F(x+w*.32)}L{F(x+w*.42)} {F(y-w*.26)}Z',light(c,.2))
def great_fish(x,y,s,c='#2c5a72',belly='#ffd9a0'):  # большая рыба, чрево светится изнутри; внутри место x-10..x+30, пол y
  d=dark(c,.25);return g(x,y,s/100,P('M-88 -22L-132 -66Q-116 -24 -134 14Q-108 2 -88 -12Z',d)+P('M-20 -72Q0 -106 34 -104Q26 -84 40 -68Z',d)+P('M-94 -18Q-60 -76 10 -76Q86 -74 100 -26Q98 -16 84 -12Q96 -6 88 4Q50 26 0 24Q-60 20 -94 -18Z',c)+P('M88 4Q50 26 0 24Q-50 20 -80 -6Q-20 16 84 -12Q96 -6 88 4Z',light(c,.35))+L('M100 -26Q84 -10 60 -10',d,3)+O(72,-36,6,'#f4efe0')+O(74,-36,3.2,'#12202a'))+glow(x-s*.06,y-s*.26,s*.5,belly,.55)+g(x,y,s/100,E(-6,-25,46,31,belly,'opacity=".9"')+L('M-34 -46Q-44 -24 -34 -4M-16 -54Q-24 -26 -16 4M6 -55Q0 -26 6 5M26 -47Q20 -26 26 -3',mix(belly,c,.3),3,'opacity=".55"')+P('M-22 14Q-6 44 -40 50Q-50 26 -40 6Z',d))
def seaweed(x,y,h,c='#1f6a5c'):return ''.join(L(f'M{x+k*9} {y}q{-10+k*3} {-h*.25*(1+k*.1):.0f} 0 {-h*.45:.0f}t{k*3} {-h*.4*(1-abs(k)*.2):.0f}',c if k%2 else light(c,.12),6) for k in(-1,0,1))
def grate(x,y,w,h,c='#15131c'):  # решётка в арке, x середина
  return L(''.join(f'M{F(x-w/2+w*i/5)} {y}V{F(y-h+(w*.5-math.sqrt(max(0,(w/2)**2-(w/2-w*i/5)**2))))}' for i in range(1,5))+''.join(f'M{F(x-w/2)} {F(y-h*k)}H{F(x+w/2)}' for k in(.22,.5,.76)),c,4)
def plume(x,y,h,w,c='#3a3038',op=.9,lean=40):  # густой столб дыма, расширяется и тает кверху
  i,m=uid(),uid();p=[(x+lean*t*t+math.sin(k*1.9)*w*.3,y-h*t,w*(.35+.8*t)) for k in range(20) for t in[k/19]]
  return f'<defs><linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{y-h-w}" y2="{y}"><stop offset="0" stop-color="{light(c,.3)}" stop-opacity="0"/><stop offset=".5" stop-color="{light(c,.1)}" stop-opacity="{op*.75:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="{op}"/></linearGradient><mask id="{m}">'+''.join(O(a,b,r,'#fff') for a,b,r in p)+f'</mask></defs><rect width="800" height="800" fill="url(#{i})" mask="url(#{m})"/>'+''.join(O(a-r*.25,b-r*.2,r*.55,light(c,.35),f'opacity="{.22*(1-k/20):.2f}"') for k,(a,b,r) in enumerate(p) if k%3==1)
def salt_pillar(x,y,s,c='#f2ece2',flip=0):  # соляной столп, очертания человека в покрывале
  return g(x,y,s/100,P('M-26 0L-22 -8L-18 -12Q-20 -50 -13 -74Q-13 -98 2 -100Q16 -98 13 -78L16 -60Q20 -30 18 -12L24 -6L28 0Z',c)+P('M2 -100Q16 -98 13 -78L16 -60Q20 -30 18 -12L24 -6L28 0H8Q12 -50 2 -100Z',dark(c,.2))+L('M-12 -58L-2 -52M-14 -34L0 -28M-15 -18L-4 -14',dark(c,.16),2.5),flip)
def waterskin(x,y,s,c='#8a5a38',rot=0):  # кожаный мех с водой, центр в x,y
  return g(x,y,s/100,P('M-34 -44L-24 -50Q-16 -34 2 -34Q42 -30 44 8Q40 44 4 44Q-34 40 -32 0Q-30 -24 -34 -44Z',c)+P('M44 8Q40 44 4 44Q-20 42 -28 22Q10 30 44 8Z',dark(c,.25))+L('M-38 -38L-22 -44','#d9c19a',6)+L('M-26 -40Q20 -76 42 -6','#4a2c1a',4),0,rot)
def spade(x,y,s,rot=0):return g(x,y,s/100,L('M0 -28V-98M-9 -98H9','#7a4e2c',6)+P('M-15 -34H15V-12Q12 -2 0 2Q-12 -2 -15 -12Z','#a7afbd')+P('M0 -34H15V-12Q12 -2 0 2Z','#7f8896'),0,rot)
def reed(x,y,s,c='#7f9a5c',broken=0,head='#7a4a2c',lean=6):  # камыш; broken: стебель надломлен, верх поник
  if not broken:return g(x,y,s/100,L(f'M0 0Q{lean*.3} -50 {lean} -84',c,2.6)+L(f'M{lean*.98} -80L{lean*1.2} -97',head,6)+L(f'M0 0Q-5 -34 -16 -56M0 0Q5 -26 15 -44',dark(c,.1),3))
  return g(x,y,s/100,L('M0 0Q1 -34 0 -62',c,3.4)+L('M0 -62L5 -58L26 -38',c,3.2)+L('M0 -62l-3 -4M1 -61l1 -6M3 -60l4 -4',light(c,.45),1.4)+L('M25 -39L37 -25',head,7)+L('M0 0Q-5 -30 -20 -46M0 0Q6 -18 20 -26',dark(c,.1),3.4))
def mustard(x,y,s,c='#6f9a3f',trunk='#5a3d24',fl='#f6d23f'):  # горчичное дерево: широкая крона в жёлтых цветах
  r=C.r;cr=[(-52,-52,17),(-34,-68,21),(-10,-80,24),(18,-82,22),(40,-68,21),(56,-50,16),(-18,-58,20),(14,-58,22),(36,-50,16),(-38,-50,15)]
  o=P('M-7 0Q-3 -18 -6 -32L-34 -52L-30 -55L-5 -40L-3 -60H3L4 -40L32 -56L36 -52L6 -30Q4 -14 8 0Z',trunk)+''.join(O(a,b,k,c) for a,b,k in cr)+''.join(O(a-4,b-6,k*.55,light(c,.14)) for a,b,k in cr[:6])
  for a,b,k in cr:
    for _ in range(16):t,q=r.uniform(0,6.28),r.uniform(.1,1)*k;o+=O(a+q*math.cos(t),b+q*math.sin(t),r.uniform(.45,.95),fl if r.random()>.3 else light(fl,.5))
  return g(x,y,s/100,o)
def sprouts(y,c='#7fb05a',n=40,x0=0,x1=W,h=(7,14)):  # всходы
  d=''
  for _ in range(n):x,k=R(x0,x1),R(*h);d+=f'M{F(x)} {F(y)}v{F(-k*.6)}q{F(-k*.3)} {F(-k*.4)} {F(-k*.6)} {F(-k*.4)}M{F(x)} {F(y-k*.6)}q{F(k*.3)} {F(-k*.4)} {F(k*.6)} {F(-k*.5)}'
  return L(d,c,2)
def throne(x,y,s,c='#7a3f2c',gold='#d9b45a'):  # спинка трона, сиденье на высоте s*.3; сидящего рисовать поверх
  return g(x,y,s/100,P('M-30 0V-100Q-30 -128 0 -132Q30 -128 30 -100V0Z',gold)+P('M-24 -4V-98Q-24 -120 0 -124Q24 -120 24 -98V-4Z',c)+O(0,-134,6,gold)+O(-30,-108,5,gold)+O(30,-108,5,gold)+B(-36,-30,72,30,dark(c,.3))+B(-38,-34,76,6,gold))
def beehive(x,y,s,c='#d9b27c',door='#4a2f26'):  # глиняный дом-улей, как в Харране
  return g(x,y,s/100,P('M-40 0V-34Q-36 -66 -10 -92Q0 -102 10 -92Q36 -66 40 -34V0Z',c)+P('M4 -98Q8 -95 10 -92Q36 -66 40 -34V0H16Q24 -56 4 -98Z',dark(c,.17))+L('M-39 -34Q0 -26 39 -34M-32 -56Q0 -48 32 -56M-20 -78Q0 -72 20 -78',dark(c,.12),2)+P('M-11 0V-24A11 11 0 0 1 11 -24V0Z',door))
def camel_drink(x,y,s,c='#a9744a',flip=0,load=None):  # верблюд пьёт, голова у x+62, высота s*.2
  d=dark(c,.22);o=L('M-22 -45L-25 0M20 -45L17 0',d,6)+L('M-28 -45L-32 0M27 -45L30 0',c,6.5)+P('M-38 -48Q-38 -66 -20 -66Q-8 -98 8 -67Q26 -66 34 -56L30 -38Q0 -34 -30 -38Q-38 -40 -38 -48Z',c)+L('M28 -52Q50 -56 54 -32',c,10)+P('M47 -36Q54 -44 61 -36L70 -24Q70 -17 63 -18L50 -24Z',c)+L('M52 -38l-5 -4',c,3)+L('M-38 -56Q-44 -46 -42 -36',d,3)
  if load:o+=P('M-24 -68Q-6 -78 14 -68L18 -42Q-4 -36 -26 -42Z',load)+P('M-26 -54L18 -54L18 -48L-26 -48Z',light(load,.35))
  return g(x,y,s/100,o,flip)
def trough(x,y,w,c='#8c7a6b'):  # каменное поило с водой
  h=w*.2;return P(f'M{F(x-w/2)} {F(y-h)}H{F(x+w/2)}L{F(x+w*.44)} {y}H{F(x-w*.44)}Z',c)+E(x,y-h,w/2,h*.28,light(c,.25))+E(x,y-h,w*.45,h*.18,'#7fb0c4')
def puppy(x,y,s,c='#c98f52',flip=0,eat=0):  # щенок; eat: нюхает землю
  d=dark(c,.25);b=L('M-18 -24V-3M14 -24V-3',d,8)+L('M-26 -24V-3M22 -24V-3',c,8.5)+P('M-36 -34Q-34 -50 -10 -48Q14 -52 30 -44Q34 -26 24 -20Q-10 -14 -30 -20Q-36 -24 -36 -34Z',c)+L('M-34 -40Q-50 -48 -46 -66',c,6)+P('M-28 -22Q0 -14 26 -22Q4 -28 -28 -22Z',light(c,.45))
  hd=O(0,0,16,c)+E(15,6,12,8,light(c,.3))+O(25,3,3.6,'#22160f')+O(6,-4,2.4,'#22160f')+P('M-4 -14Q-22 -10 -18 14Q-10 18 -4 2Z',d)
  return g(x,y,s/100,b+(g(38,-22,1,hd,0,28) if eat else g(32,-56,1,hd)),flip)
def crutch(x,y,s,rot=0,c='#8a5f3a'):return g(x,y,s/100,L('M0 0V-92M-4 -40H8',c,5)+L('M-13 -94Q0 -88 13 -94',dark(c,.2),7),0,rot)
def newborn(x,y,s,wrap='#efe2c6',hair='#5a3a26',skin='#d9a27c',shaggy=0):  # младенец лежит, головой вправо; ножка у x-s*.5
  r=C.r;o=L('M-30 -12L-50 -10',skin,9)+E(-54,-12,5,7,skin)+P('M-38 -2Q-42 -26 -14 -30Q16 -32 24 -22Q28 -6 18 0Z',wrap)+P('M-38 -2Q-20 -10 22 -8Q22 -2 18 0Z',dark(wrap,.16))
  if shaggy:o+=L(''.join(f'M{F(a)} {F(b)}q3 4 1 9' for a,b in[(r.uniform(-34,18),r.uniform(-26,-9)) for _ in range(46)]),hair,2)
  o+=O(36,-20,16,skin)+P('M22 -12Q16 -36 34 -38Q52 -38 52 -24Q44 -32 34 -29Q28 -26 28 -14Z',hair)
  if shaggy:o+=L('M22 -14l-4 4M20 -22l-6 2M22 -30l-6 -3M28 -36l-4 -5M36 -38l0 -6M44 -36l4 -5M50 -30l5 -3',hair,3.5)
  return g(x,y,s/100,o)
def bearing(x,y,s,c='#5a3a26',flip=0):  # крест на плече идущего, ставить поверх фигуры той же высоты
  return g(x,y,s/100,L('M22 -96L-52 -8',c,7)+L('M-4 -98L30 -70',dark(c,.15),7)+L('M8 -68Q16 -62 11 -76',SKIN,5),flip)
def veil(x,y,s,c='#fff8f0',flip=0,op=.8):  # покрывало поверх стоящей фигуры
  return g(x,y,s/100,P('M0 -101Q14 -101 13 -86L15 -62Q20 -36 18 -14Q0 -6 -22 -14Q-22 -50 -12 -76Q-14 -100 0 -101Z',c,f'opacity="{op}"')+L('M-11 -74Q-17 -44 -16 -16M-4 -76Q-6 -44 -5 -12M8 -70Q10 -40 8 -12',dark(c,.18),1.6),flip)
