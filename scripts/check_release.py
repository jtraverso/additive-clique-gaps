from pathlib import Path
import sys,hashlib,subprocess,zipfile
r=Path(__file__).resolve().parents[1]
f=r/'manifest_sha256.txt'
def check(ok,msg):
    if not ok:raise ValueError(msg)
expected={s.split(None,1)[1]:s.split(None,1)[0] for s in f.read_text(encoding='utf8').splitlines()}
actual={p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in r.rglob('*') if p.is_file() and p!=f and '.git' not in p.parts and '__pycache__' not in p.parts}
check(expected==actual,'repository checksums')
with zipfile.ZipFile(r/'archives/additive-clique-gaps-v1.0.zip') as z:
    check(z.testzip() is None,'CRC')
    # The v1.0 archive predates the alphaXiv link and this check.
    frozen={p:v for p,v in actual.items() if not p.startswith('archives/')}
    frozen['README.md']='0596b3748ae67de237494a782c34f0e7193270d8866491a07a1fc65fcfed2e8c'
    frozen['scripts/check_release.py']='b591abec7884f4daa60c18c5794cb8b7be102ef21b2d86e41364d72a88ae991d'
    check({p:hashlib.sha256(z.read(p)).hexdigest() for p in z.namelist()}==frozen,'archive contents')
for script in ['verify','check_bands','check_axioms']:
    subprocess.run([sys.executable,'-B','-X','utf8',str(r/'preprints/ADDITIVE_GAPS/03_reproducibility'/(script+'.py'))],check=True)
print('PASS repository',len(actual)+1,'files')
