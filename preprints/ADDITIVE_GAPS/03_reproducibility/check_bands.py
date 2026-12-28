"""Match the typeset band table to Lean and replay its inequalities exactly."""
from pathlib import Path
from fractions import Fraction as F
from zipfile import ZipFile
import json, re
R = Path(__file__).resolve().parents[1]
def require(ok, label):
    if not ok:
        raise ValueError(label)
def printed_rows(text):
    text = text.split(r'[a,b]&k&p&x&u&v&')[1].split(r'\hline')[1].split(r'\end{array}')[0]
    rows = []
    for line in text.strip().splitlines():
        cells = line.rstrip('\\').split('&')
        for j in (0, 6):
            if not cells[j].strip():
                continue
            span = list(map(int, cells[j].split(r'\text{--}')))
            rows.append((span[0],span[-1],*map(int,cells[j+1:j+6])))
    return sorted(rows)
def lower(j,y):
    return F(69,100)*j + 1 - F(2)**j/y

with ZipFile(next((R/'05_formalization').glob('*.zip'))) as z:
    code = '\n'.join(z.read(n).decode('utf8') for n in z.namelist()
                     if n.startswith('s66-lean/AllN/') and n.endswith('.lean'))
    recorded = json.loads(z.read('s66-lean/AllN/checked.json'))['rows']
rows = sorted(tuple(map(int,s.split())) for s in re.findall(r'apply rowOK \(L:=L\) ((?:\d+ ){7})',code))
require(len(rows)==len(recorded)==33,'band count')
for lang in ('en','es'):
    for ext in ('md','tex'):
        path = R/'01_manuscript'/f'gaps-{lang}.{ext}'
        require(printed_rows(path.read_text(encoding='utf8')) == rows, path.name)
require(F(139,138)**96 < 2 < F(40139,40000)**200,'logarithm constants')
start = 30
for (a,b,k,p,x,u,v), proof in zip(rows,recorded):
    require(start==a<=b and proof['interval']==[a,b],a)
    start = b+1
    r = k*(k-1)//2
    w = lower(u,a+2)
    up = F(139,200)*p + F(x,2**p)-1
    f = F(1,2*r)+F(3,2*32**4)+F(33,16*x)+F(2,x*x)
    it = F(99,100)*(a-8)-r*(1+2*up)
    cost = F(3,4)*w+lower(v,w)/4+F(45,8)-b*f
    require(it==F(proof['iteration'])>0 and cost==F(proof['cost'])>0,a)
require(start==4097,'last band')
# For positive rational y, (y**(1/N)) between 1+a/N and 1+b/N
# gives a/(1+a/N) < log y < b. Use rational bounds at both stages.
def log_bounds(y):
    N = 8192
    lo,hi = 0,50000
    while hi-lo>1:
        mid=(hi+lo)//2
        if F(N*10000+mid,N*10000)**N < y:
            lo=mid
        else:
            hi=mid
    a,b=F(lo,10000),F(hi,10000)
    require((1+a/N)**N<y<(1+b/N)**N,'power bracket')
    return a/(1+a/N), b
z=log_bounds(36)[0]
require(3*z/4+log_bounds(z)[0]/4+F(45,8)>F(863,100),'B(34)')
z=log_bounds(37)[1]
require(3*z/4+log_bounds(z)[1]/4+F(45,8)<F(866,100),'B(35)')
print('PASS: 33 printed bands, exact margins, and height comparison at 34 and 35')
