#!/usr/bin/env python3
"""Толкования стихов «Словолиста».
  notes.py next [N]  показать следующие главы без толкований (около N стихов) с оригиналом
  notes.py build     проверить tools/src/*.txt и собрать notes/N.json, NOTED и номер кэша
  notes.py stats     сколько сделано"""
import json,csv,glob,re,unicodedata as U,xml.etree.ElementTree as E,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=os.environ.get('ORIG',os.path.dirname(R))
GP=O+'/byztxt/byzantine-majority-text/editions/rp2005/csv/accented/no-variants/';HP=O+'/openscriptures/morphhb/wlc/'
sh='Быт Исх Лев Чис Втор Нав Суд Руф 1Цар 2Цар 3Цар 4Цар 1Пар 2Пар Ман 1Ездр Неем 2Ездр Тов Иудф Есф Иов Пс Притч Еккл Песн Прем Сир Ис Иер Плач ПослИер Вар Иез Дан Ос Иоил Ам Авд Ион Мих Наум Авв Соф Агг Зах Мал 1Мак 2Мак 3Мак 3Ездр Мф Мк Лк Ин Деян Иак 1Пет 2Пет 1Ин 2Ин 3Ин Иуд Рим 1Кор 2Кор Гал Еф Флп Кол 1Фес 2Фес 1Тим 2Тим Тит Флм Евр Откр'.split()
G=dict(zip('Ин Мф Мк Лк Деян Рим 1Кор 2Кор Гал Еф Флп Кол 1Фес 2Фес 1Тим 2Тим Тит Флм Евр Иак 1Пет 2Пет 1Ин 2Ин 3Ин Иуд Откр'.split(),'JOH MAT MAR LUK ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAM 1PE 2PE 1JO 2JO 3JO JUD REV'.split()))
H=dict(zip('Пс Притч Быт Исх Ис Еккл Руф Ион Дан Иов Песн 1Цар 2Цар 3Цар 4Цар Нав Суд Втор Лев Чис Иер Плач Иез Ос Иоил Ам Авд Мих Наум Авв Соф Агг Зах Мал 1Пар 2Пар 1Ездр Неем Есф'.split(),'Ps Prov Gen Exod Isa Eccl Ruth Jonah Dan Job Song 1Sam 2Sam 1Kgs 2Kgs Josh Judg Deut Lev Num Jer Lam Ezek Hos Joel Amos Obad Mic Nah Hab Zeph Hag Zech Mal 1Chr 2Chr Ezra Neh Esth'.split()))
bare=lambda s:''.join(c for c in U.normalize('NFD',s.lower()) if not U.combining(c)).replace('ς','σ')
cons=lambda s:re.sub('[^א-ת]','',s)
def greek(b):return {(int(r['chapter']),int(r['verse'])):re.findall(r"[^\W\d_]+",U.normalize('NFC',r['text'])) for r in csv.DictReader(open(GP+G[b]+'.csv'))}
def heb(b):
  n='{http://www.bibletechnologies.net/2003/OSIS/namespace}';o={}
  for v in E.parse(HP+H[b]+'.xml').iter(n+'verse'):
    _,c,k=v.get('osisID').split('.');o[int(c),int(k)]=[''.join(w.itertext()).replace('/','') for w in v.iter(n+'w')]
  return o
def place(b,c,v):  # синодальный номер псалма -> еврейский
  if b!='Пс':return c,v
  if c==9 and v>21:return 10,v-21
  if 10<=c<=112:return c+1,v
  if c==113:return (114,v) if v<9 else (115,v-8)
  if c==114:return 116,v
  if c==115:return 116,v+9
  if 116<=c<=145:return c+1,v
  if c==146:return 147,v
  if c==147:return 147,v+11
  return c,v
S={}
def words(b,c,v):  # сам стих, а если счёт стихов сдвинут, то и соседние
  if b not in S:S[b]=greek(b) if b in G else heb(b)
  C,V=place(b,c,v);return [S[b].get((C,V),[]),S[b].get((C,V-1),[])+S[b].get((C,V+1),[])]
def tr(w):  # русская запись греческого слова с ударением
  d=U.normalize('NFD',w.lower());L=[]
  for c in d:
    if U.combining(c):L[-1][1].add(c)
    else:L.append([c,set()])
  R='\u0314';AC={'\u0301','\u0300','\u0342'};D='\u0308';o='';i=0
  T=dict(zip('αβγδεζηθικλμνξοπρσςτυφχψω',['а','б','г','д','е','з','э','т','и','к','л','м','н','кс','о','п','р','с','с','т','ю','ф','х','пс','о']))
  P={'αι':'ай','ει':'ей','οι':'ой','υι':'юй','ου':'у','αυ':'ав','ευ':'ев','ηυ':'эв'}
  while i<len(L):
    c,m=L[i];nx=L[i+1] if i+1<len(L) else None
    if nx and c+nx[0] in P and D not in nx[1] and not (m&AC) and not (i==0 and R in m):
      s=P[c+nx[0]];mm=nx[1];i+=2
    elif c=='γ' and nx and nx[0] in 'γκχξ':s='н';mm=m;i+=1
    else:s=T[c];mm=m;i+=1
    if mm&AC:
      s=s[0]+'\u0301'+s[1:]
    if R in mm and c!='ρ':s='х'+s
    if s[0]=='е' and not o:s='э'+s[1:]
    o+=s
  a=o.find('\u0301');o=o[:a+1]+o[a+1:].replace('\u0301','')
  return o if len(re.findall('[аеиоуэюя]',o))>1 else o.replace('\u0301','')
BK={};ABOUT={}
def bible(b):
  if b not in BK:BK[b]=json.load(open(f'{R}/data/{sh.index(b)}.json'))
  return BK[b]
def load():
  out={};bad=[];warn=[]
  for f in sorted(glob.glob(R+'/tools/src/*.txt')):
    b=c=None
    for n,l in enumerate(open(f),1):
      l=l.rstrip('\n');at=f'{os.path.basename(f)}:{n}'
      if l.startswith('#'):b,c=l[2:].split();c=int(c);continue
      if not l.strip():continue
      if l[0]=='*':
        p=l.split('|')
        if len(p)!=3 or not p[1].strip() or not p[2].strip():bad.append(f'{at} строка о главе: *|о чём глава|вопрос к себе')
        else:ABOUT[b,c]=p[1:]
        continue
      if l[0] in '+~=':
        p=l[1:].split('|');k=(b,c,int(p[0]));n=dict(zip('+~=',(4,5,6)))[l[0]]
        if len(p)!=2 or not p[1].strip() or k not in out:bad.append(f'{at} строка {l[0]} идёт после своего стиха, полей 2');continue
        x=out[k];x+=['']*(n+1-len(x));t=p[1].strip()
        if x[n]:bad.append(f'{at} повтор строки {l[0]} у {k}')
        if n==6:
          q=[z.strip() for z in t.split(';') if z.strip()]
          for z in q:
            m=re.match(r'(\S+) (\d+):(\d+) — .+',z)
            if not m or m[1] not in sh:bad.append(f'{at} ссылка «{z}»: нужен вид «Рим 8:28 — чем связан», сокращения как в BOOKS');continue
            B=bible(m[1]);C,V=int(m[2]),int(m[3])
            if not(1<=C<=len(B) and 1<=V<=len(B[C-1])):bad.append(f'{at} нет стиха {z}')
            elif (m[1],C,V)==k:bad.append(f'{at} ссылка на самого себя')
          t='\n'.join(q)
        x[n]=t;continue
      p=l.split('|');k=(b,c,int(p[0]));need=4 if b in G else 5
      if len(p)!=need or not all(x.strip() for x in p):bad.append(f'{at} нужно полей: {need}');continue
      if not 1<=k[2]<=len(bible(b)[c-1]):bad.append(f'{at} нет такого стиха');continue
      if k in out:bad.append(f'{at} повтор {k}')
      if p[2]=='-':
        if words(*k)[0]:bad.append(f'{at} прочерк можно ставить, только если стиха нет в оригинале')
        out[k]=[p[1],'','',''];continue
      same=(lambda x:bare(x)==bare(p[2])) if b in G else (lambda x:cons(p[2]) and cons(p[2]) in cons(x))
      a,z=words(*k);m=[w for w in a if same(w)]
      if not m:
        m=[w for w in z if same(w)]
        if not m and not a:m=[w for x in S[b].values() for w in x if same(w)]
        if not m:bad.append(f'{at} {b} {c}:{k[2]} слова «{p[2]}» нет в оригинале: {" ".join(a)}');continue
        warn.append(f'{at} в этом стихе слова нет, оно найдено рядом: проверьте, что оно относится к этому стиху')
      if b in G:
        w=U.normalize('NFD',m[0].lower()).replace('\u0300','\u0301');q=re.search('[\u0301\u0342]',w)
        w=U.normalize('NFC',w[:q.end()]+re.sub('[\u0301\u0342]','',w[q.end():]) if q else w);t=tr(w)
      else:w,t=p[2],p[3]
      out[k]=[p[1],w,t,p[-1]]
  return out,bad,warn
def chap():  # пояснения к главам из chapters.js
  t=open(R+'/chapters.js').read();i=t.index('const CHAP={')+11;j=t.index('\n};',i)
  return t,i,j,json.loads(t[i:j]+'}')
def main():
  cmd=sys.argv[1] if len(sys.argv)>1 else 'stats';out,bad,warn=load();order=[b for b in sh if b in G or b in H]  # по порядку, с Бытия
  if cmd=='next':
    left=int(sys.argv[2]) if len(sys.argv)>2 else 250
    have=chap()[3]
    for b in order:
      for c,ch in enumerate(bible(b),1):
        if b=='Пс' and c==151:continue
        R1=range(1,len(ch)+1);miss=[v for v in R1 if (b,c,v) not in out];add=[v for v in R1 if (b,c,v) in out and len(out[b,c,v])<7]
        ab=(b,c) not in ABOUT and f'{sh.index(b)}-{c}' not in have
        if not miss and not add and not ab:continue
        if left<=0:return
        print(f'# {b} {c}   (файл tools/src/{sh.index(b)}-*.txt)'+('   НУЖНА СТРОКА * О ГЛАВЕ' if ab else ''))
        if add:print('ДОПОЛНИТЬ строками ~ и = (толкование уже есть, не переписывать):')
        for v in add:print(f'{v}. {ch[v-1]}')
        if add and miss:print('НАПИСАТЬ ЦЕЛИКОМ:')
        for v in miss:print(f'{v}. {ch[v-1]}\n   = {" ".join(words(b,c,v)[0])}')
        left-=len(miss)+len(add)/2
    return
  for x in warn:print('ВНИМАНИЕ',x)
  for x in bad:print('ОШИБКА',x)
  for b,c in sorted({k[:2] for k in out}):
    miss=[v for v in range(1,len(bible(b)[c-1])+1) if (b,c,v) not in out]
    if miss:print('НЕ ХВАТАЕТ',b,c,miss);bad.append('')
  total=sum(len(ch) for b in order for ch in bible(b));full=sum(len(x)>6 for x in out.values());print(f'Толкований: {len(out)}, из них полных: {full}, ошибок: {len(bad)}, всего в плане: {total}')
  if cmd!='build':return
  if bad:sys.exit('Не собрано: сначала исправьте ошибки')
  D={}
  for (b,c,v),x in out.items():D.setdefault(sh.index(b),{})[f'{c}-{v}']=x
  os.makedirs(R+'/notes',exist_ok=True)
  for i,d in D.items():json.dump(d,open(f'{R}/notes/{i}.json','w'),ensure_ascii=False,separators=(',',':'))
  if ABOUT:
    t,i,j,o=chap();o.update({f'{sh.index(b)}-{c}':x for (b,c),x in ABOUT.items()})
    o=dict(sorted(o.items(),key=lambda z:[int(y) for y in z[0].split('-')]))
    open(R+'/chapters.js','w').write(t[:i]+'{\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,ensure_ascii=False,separators=(',',':')) for k,v in o.items())+t[j:])
  p=R+'/chapters.js';s=open(p).read();s,n=re.subn(r'const NOTED=\[[^\]]*\]','const NOTED='+json.dumps(sorted(D)),s);assert n==1;open(p,'w').write(s)
  p=R+'/sw.js';s=open(p).read();old=re.search(r'svitok-(\d+)',s)[0];new='svitok-%d'%(int(old[7:])+1)
  open(p,'w').write(s.replace(old,new));p=R+'/README.md';s=open(p).read();open(p,'w').write(s.replace(old,new));print('Собрано, кэш',new)
if __name__=='__main__':main()
