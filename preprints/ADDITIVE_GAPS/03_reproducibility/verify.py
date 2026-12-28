"""Run with Python 3.10+ and PyMuPDF. For fresh Lean compilation see REPLAY.md."""
from pathlib import Path
import json,re,subprocess,hashlib,zipfile,sys
import pymupdf as pdf
R=Path(__file__).resolve().parents[1]
M=R/'01_manuscript'
A=R/'02_validation'
def read(p):return p.read_text(encoding='utf8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok,where):
    if not ok:raise ValueError(where)
def formulas(p):
    return [re.sub(r'\\text\{[^}]*\}',r'\\text{}',s) for s in re.findall(r'\$\$.*?\$\$|\$[^$]+\$|' + chr(96)+'[^'+chr(96)+']+'+chr(96),p,re.S)]
def test():
    ar=next((R/'05_formalization').glob('*.zip'))
    with zipfile.ZipFile(ar) as z:
        check(z.testzip() is None,'archive CRC')
        sums=z.read('SHA256SUMS').decode('utf8').splitlines()
        for l in sums:
            h,f=l.split(None,1)
            check(hashlib.sha256(z.read(f)).hexdigest()==h,f)
        check(len(sums)+1==len(z.namelist()),'unlisted files')
        approved=json.loads(z.read('s66-lean/AllN/checked.json'))
        bands=approved['rows']
        check(len(bands)==33 and bands[0]['interval'][0]==30 and bands[-1]['interval'][1]==4096,'bands')
        for left,right in zip(bands,bands[1:]):
            check(left['interval'][1]+1==right['interval'][0],'continuity')
    texts=[read(M/f'gaps-{lang}.md').strip().split('\n\n') for lang in ['en','es']]
    check(len(texts[0])==len(texts[1]),'paragraph count')
    items=0
    for i,(en,es) in enumerate(zip(*texts)):
        check(formulas(en)==formulas(es),f'notation mismatch {i}')
        items+=len(formulas(en))
        if en.startswith('['):check(en==es,'bibliography')
    check(len([s for s in texts[0] if re.match(r'^\[\d+\]',s)])==13,'references')
    renders={}
    for lang,p in zip(('en','es'),texts):
        md='\n\n'.join(p)
        expected=set(re.findall(r'<(https://[^>]+)>',md))
        tex=read(M/f'gaps-{lang}.tex')
        check(re.findall(r'\\tag\{(\d+)\}',tex)==re.findall(r'\\tag\{(\d+)\}',md),'tags')
        d=pdf.open(M/f'gaps-{lang}.pdf')
        links=[j for page in d for j in page.get_links()]
        found={j.get('uri') for j in links}
        check(expected<=found and len(expected)>=14,('missing URL',expected-found))
        check(all(j['kind'] not in [pdf.LINK_LAUNCH,pdf.LINK_GOTOR] for j in links),'local PDF links')
        for num,page in enumerate(d,1):
            check(len(page.get_text().strip())>150,(lang,num,'empty page'))
            for x,y,u,v,*_ in page.get_text('blocks'):
                check(x>18 and y>10 and u<page.rect.width-15 and v<page.rect.height-10,(lang,num,'margins'))
        renders[lang]=dict(pages=len(d),visible_urls=len(expected),links=len(links))
    values=json.loads(subprocess.check_output([sys.executable,'-B',str(R/'03_reproducibility/fibers.py')]))
    check(values==json.loads(read(A/'fibers.json')),'finite certificates')
    ref=json.loads(read(A/'references.json'))
    for i,t in enumerate([t for t in texts[0] if re.match(r'^\[\d+\]',t)],1):
        check(ref[str(i)]['url'] in t and ref[str(i)]['evidence']['status']==200,('reference',i))
    for f in (R/'04_integrity/SHA256SUMS',):
        if f.exists():
            files={p.relative_to(R).as_posix():sha(p) for p in R.rglob('*') if p.is_file() and p!=f and '.git' not in p.parts and '__pycache__' not in p.parts}
            recorded={l.split(None,1)[1]:l.split(None,1)[0] for l in read(f).splitlines()}
            check(files==recorded,'edition manifest')
    return dict(status='PASS',paragraphs=len(texts[0]),notation_items=items,display_equations=sum(s.startswith('$$') for s in texts[0]),references=len(ref),pdf=renders,lean_archive=sha(ar),frozen_files=len(sums),intervals=len(bands),finite_instances=len(values))
if __name__=='__main__': print(json.dumps(test(),indent=2))