from pathlib import Path
import re, hashlib
root=Path(__file__).resolve().parents[1]
p=root/'README.md'
s=p.read_text(encoding='utf-8-sig')
for name in ('victory-hero.gif','victory-motion.gif'):
    version=hashlib.sha256((root/'assets'/name).read_bytes()).hexdigest()[:12]
    pattern=r'assets/'+re.escape(name)+r'(?:\?v=[a-f0-9]+)?'
    s,n=re.subn(pattern,'assets/'+name+'?v='+version,s)
    if n!=1: raise SystemExit(f'Expected one README reference for {name}, got {n}')
s=s.replace('Animated Victory portrait','Animated chibi developer raising a victory sign')
p.write_text(s,encoding='utf-8')
print('README animation links updated.')

p=root/'scripts'/'motion.py'
s=p.read_text(encoding='utf-8-sig')
old="    svg=(A/(src+'.svg')).read_text(encoding='utf-8-sig');make(out,raster(svg),kind,svg)"
new="    if src == 'hero' and (A/out).exists(): continue\n"+old
if new not in s:
    if old not in s: raise SystemExit('Unexpected motion.py layout; do not overwrite custom GIFs.')
    s=s.replace(old,new,1)
old="if '--live-only' not in sys.argv:\n    portrait="
new="if '--live-only' not in sys.argv and not (A/'victory-motion.gif').exists():\n    portrait="
if new not in s:
    if old not in s: raise SystemExit('Unexpected portrait renderer; inspect motion.py.')
    s=s.replace(old,new,1)
p.write_text(s,encoding='utf-8')
print('Custom GIFs protected from regeneration.')
