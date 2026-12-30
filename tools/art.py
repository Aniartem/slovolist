#!/usr/bin/env python3
"""art.py build [--sheet файл.html]  собрать pics/*.svg и pics.js из tools/art/*.py
art.py next [N] [ВЗ|НЗ]  следующие главы без картинки с коротким смыслом"""
import sys,os,re,glob,json,random,hashlib
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(D);sys.path.insert(0,D);sys.dont_write_bytecode=True
import artkit as K, notes as N
def load():
  out={}
  def pic(b,c,v,alt):
    def deco(f):
      k=(N.sh.index(b),c,v)
      if k in out:sys.exit(f'Повтор {b} {c}:{v}')
      if not 1<=v<=len(N.bible(b)[c-1]):sys.exit(f'Нет стиха {b} {c}:{v}')
      if len(alt)<8:sys.exit(f'Нужна подпись {b} {c}:{v}')
      K.C.n=0;K.C.r=random.Random(int(hashlib.md5(f'{b}{c}{v}'.encode()).hexdigest()[:8],16));out[k]=(alt,f());return f
    return deco
  for f in sorted(glob.glob(D+'/art/*.py')):exec(compile(open(f).read(),f,'exec'),{**{k:getattr(K,k) for k in dir(K) if k[0]!='_'},'pic':pic})
  return out
if __name__=='__main__':
  o=load();cmd=sys.argv[1] if len(sys.argv)>1 else 'build'
  if cmd=='next':
    left=int(sys.argv[2]) if len(sys.argv)>2 else 30;have=N.chap()[3];part=sys.argv[3].upper() if len(sys.argv)>3 else '';need=lambda i,c:min(4,-(-len(N.bible(N.sh[i])[c-1])//10));got={}
    for k in sorted(o):got.setdefault(k[:2],[]).append(k[2])
    if part=='СЧЁТ':
      a=sum(need(i,c) for i,b in enumerate(N.sh) for c in range(1,len(N.bible(b))+1));sys.exit(f'Картинок {len(o)} из примерно {a}')
    for i,b in enumerate(N.sh):
      for c in range(1,len(N.bible(b))+1):
        if len(got.get((i,c),[]))>=need(i,c) or part=='ВЗ' and i>=51 or part=='НЗ' and i<51:continue
        if left<=0:sys.exit()
        h=got.get((i,c),[]);m=need(i,c)-len(h);a=have.get(f'{i}-{c}');print(f'{b} {c}: нарисовать {m}'+(f', уже есть с стихов {h}' if h else '')+f', всего стихов {len(N.bible(b)[c-1])} (файл tools/art/{i}-*.py):',a[0] if a else 'пояснения нет, прочитай data/%d.json, глава %d'%(i,c));left-=m
    sys.exit()
  os.makedirs(R+'/pics',exist_ok=True);T={}
  for (b,c,v),(alt,s) in sorted(o.items()):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" preserveAspectRatio="xMidYMax slice"><title>{alt}</title>{s}</svg>'
    import xml.dom.minidom as M;M.parseString(svg)
    if len(svg)>90000:print('ТЯЖЁЛАЯ',b,c,v,len(svg))
    open(f'{R}/pics/{b}-{c}-{v}.svg','w').write(svg);T.setdefault(f'{b}-{c}',[]).append(v)
  keep={f'{b}-{c}-{v}.svg' for b,c,v in o}
  for f in os.listdir(R+'/pics'):
    if f not in keep:os.remove(R+'/pics/'+f)
  open(R+'/pics.js','w').write('// Иллюстрации: глава -> с каких стихов начинается картинка. Файл собирает tools/art.py\nconst PICS='+json.dumps(T,separators=(',',':'))+';\n')
  p=R+'/sw.js';s=open(p).read();old=re.search(r'svitok-(\d+)',s)[0];new='svitok-%d'%(int(old[7:])+1);open(p,'w').write(s.replace(old,new))
  p=R+'/README.md';s=open(p).read();open(p,'w').write(s.replace(old,new));print('Кэш',new)
  print('Картинок:',len(o),'глав:',len(T),'размер, КБ:',sum(os.path.getsize(f'{R}/pics/{f}') for f in keep)//1024)
  if '--sheet' in sys.argv:  # лист для просмотра: так видно на телефоне
    n=[a for a in sys.argv if re.match(r'^\d+-',a)] or None;L=[k for k in sorted(o) if not n or f'{k[0]}-{k[1]}' in n]
    open(sys.argv[sys.argv.index('--sheet')+1],'w').write('<body style="margin:0;background:#111;display:flex;flex-wrap:wrap;gap:8px;font:13px sans-serif;color:#fff">'+''.join(f'<div style="width:300px"><img src="file://{R}/pics/{b}-{c}-{v}.svg" style="width:300px;height:649px;object-fit:cover;object-position:50% 100%"><br>{N.sh[b]} {c}:{v}</div>' for b,c,v in L))
