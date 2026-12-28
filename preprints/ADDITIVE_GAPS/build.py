from pathlib import Path
import re,os,sys,hashlib,json,subprocess
import pymupdf as pdf
rc=Path(__file__).resolve().parent
man=rc/'01_manuscript'
os.chdir(man)
lang=sys.argv[1]
stem='gaps-'+lang
assert lang in ('es','en')
es=lang=='es'
md=Path(stem+'.md').read_text('utf8')
orig=Path('gaps-en.md').read_text('utf8').strip().split('\n\n')
parts=md.strip().split('\n\n')
assert len(parts)==len(orig)
title=parts[0][2:]
outdir=rc/'02_validation'/lang
outdir.mkdir(exist_ok=True,parents=True)
base=(rc/'03_reproducibility/template.tex').read_text('utf8')
top=base.replace('@@TITLE@@',title).replace('@@DATE@@',parts[1].splitlines()[-3].strip())
if es:
 top=top.replace('american,11pt','11pt').replace('[american]{babel}','[spanish,es-noshorthands,es-nodecimaldot]{babel}').replace('en-US','es-CL').replace('Independent researcher','Investigador independiente')
def fmt(x):
    def other(s):
        if s.startswith('$'):return s
        if s.startswith('<'):return r'\url{'+s[1:-1]+'}'
        if s.startswith(chr(96)):return r'\texttt{'+s[1:-1].replace('_',r'\_')+'}'
        s=s.replace('&',r'\&').replace('~',r'\textasciitilde{}')
        s=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',s)
        return re.sub(r'\*(.+?)\*',r'\\emph{\1}',s)
    return ''.join(other(s) for s in re.split(r'(\$[^$]+\$|<https://[^>]+>|\x60[^\x60]+\x60)',x) if s)

cover=parts[1].splitlines()
top=top.replace(cover[-3].strip()+'}',cover[-3].strip()+r'\\[3pt]\small '+fmt(cover[-2].strip())+r'\\\small '+fmt(cover[-1].strip())+'}')
out=[top]
for i in range(2,len(parts)):
 p=parts[i];e=orig[i]
 if e.startswith('## '):
  q=r'\Needspace{8\baselineskip}'+r'\subsection{'+p[3:]+'}'
 elif e.startswith('### '):q=r'\Needspace{6\baselineskip}\subsubsection{'+p[4:]+'}'
 elif e.startswith('$$'):
  assert p.endswith('$$')
  q='\\[\n'+p[2:-2].strip()+'\n\\]'
 elif e.startswith('!['):
  q=r'\begin{figure}[H]\centering\includegraphics[width=.51\linewidth]{cycle.pdf}\caption{'+fmt(p[2:p.index('](')])+r'}\end{figure}'
 elif i in (4,5):q=r'{\small '+fmt(p)+r'\par}'
 elif e.startswith(('**Lemma','**Theorem')):q=r'\Needspace{7\baselineskip}'+fmt(p)
 elif e.startswith('**Proof'):q=fmt(p).replace(r'\textbf',r'\emph',1)
 elif e.startswith('['):q=r'\noindent{}'+fmt(p)
 else:q=fmt(p)
 if e=='## References':q+=r'\begingroup\small\raggedright\setlength{\parskip}{3pt}'
 if e.startswith('## Appendix C.'):q=r'\clearpage'+q
 if i in (166,192,216,219) or e.startswith(('Label the vertices bijectively','For exact decompositions,','Taking $j=k$','Initially we partition','To attain the bound','For a pair of parts')):q=r'\Needspace{8\baselineskip}'+q
 if e.startswith('### B.4.'):q=r'\Needspace{14\baselineskip}'+q
 out.append(q.replace(' $\\square$',r'\unskip\nobreak\hfill$\square$'))
tex='\n\n'.join(out)+r'\endgroup'+'\n\\end{document}\n'
Path(stem+'.tex').write_text(tex,encoding='utf8',newline='\n')
for j in (1,2):
 run=subprocess.run(['tectonic','--keep-logs',stem+'.tex'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 (outdir/f'pass{j}.txt').write_bytes(run.stdout)
 if run.returncode: print(run.stdout.decode('utf8','replace')[-820:]);sys.exit(run.returncode)
log=Path(stem+'.log')
s=log.read_text(encoding='utf8',errors='replace')
(outdir/'typeset.log').write_bytes(log.read_bytes())
log.unlink()
warn=[l for l in s.splitlines() if re.search('Overfull|Missing character|undefined references|undefined control|LaTeX Warning:',l)]
d=pdf.open(stem+'.pdf')
uris={j['uri'] for p in d for j in p.get_links() if j.get('uri')}
missing=set(re.findall(r'<(https://[^>]+)>',md))-uris
print(lang,len(d),warn[:12],missing,flush=True)
for i,p in enumerate(d,1):
 p.get_pixmap(matrix=pdf.Matrix(.93,.93)).save(str(outdir/f'page{i}.png'))
(outdir/'render.json').write_text(json.dumps(dict(pages=len(d),lengths=[len(p.get_text()) for p in d],urls=sorted(uris),warnings=warn,missing=sorted(missing)),indent=2))
