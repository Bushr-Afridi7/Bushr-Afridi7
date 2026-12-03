import os, json, math, urllib.request, datetime, html, base64
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'assets'; A.mkdir(exist_ok=True)
USER='Bushr-Afridi7'; C=['#ff876e','#ef476f','#7b9cff','#45d6aa','#e9b45b','#b695ee']
def t(x,y,s,size=19,color='#e7ebff',weight=400):return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(str(s))}</text>'
def rect(x,y,w,h,fill='#20172d',stroke='#5b365a',r=12):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def wrap(h,body):return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="{h}" viewBox="0 0 900 {h}"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#120e20"/><stop offset="1" stop-color="#24152f"/></linearGradient><radialGradient id="halo"><stop stop-color="#fa5468" stop-opacity=".45"/><stop offset="1" stop-color="#fa5468" stop-opacity="0"/></radialGradient></defs><g font-family="Segoe UI,Arial,sans-serif"><rect x="1" y="1" width="898" height="{h-2}" rx="19" fill="url(#bg)" stroke="#773e69"/><path d="M20 55V20H55 M845 20H880V55 M20 {h-55}V{h-20}H55 M845 {h-20}H880V{h-55}" fill="none" stroke="#ef476f" stroke-width="2" opacity=".7"/>{body}</g></svg>'''
def save(name,h,b): (A/(name+'.svg')).write_text(wrap(h,b),encoding='utf-8')
def header(k,title):return t(32,35,k,13,'#ff8b86',700)+t(32,66,title,27,'#f6f4ff',700)
def photo(name,x,y,w,h,clip):
 data=base64.b64encode((A/name).read_bytes()).decode('ascii')
 return f'<defs><clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath></defs><image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{clip})" xlink:href="data:image/jpeg;base64,{data}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="#f4779a" stroke-width="1.5"/>'
save('hero',300,photo('victory-banner.jpg',1,1,898,298,'heroImage')+'<rect x="2" y="2" width="896" height="296" rx="13" fill="none" stroke="#ff8c91" stroke-width="2"><animate attributeName="stroke-opacity" values=".35;1;.35" dur="3s" repeatCount="indefinite"/></rect>')
save('ninja-way',260,header('01 / ABOUT ME','About Me')+photo('victory-portrait.jpg',32,83,174,155,'aboutPhoto')+rect(232,84,635,153)+''.join(t(254,112+i*36,s,18,'#dce5ff') for i,s in enumerate(['◈  Building practical software and web applications','◈  Exploring machine learning with Python','◈  Working with C# and ASP.NET Core MVC','◈  Learning through real projects and experimentation'])))
tech=['Python','C#','ASP.NET Core','SQL Server','TypeScript','HTML','CSS','Scikit-learn','Streamlit','Git','GitHub','VS Code']
save('jutsu-stack',270,header('02 / TECHNOLOGY STACK','Technical Skills')+photo('victory-portrait.jpg',32,83,174,162,'stackPhoto')+''.join(rect(235+(i%3)*210,87+(i//3)*40,195,33,'#291b36',C[i%6],7)+t(247+(i%3)*210,109+(i//3)*40,'◆  '+s,15,C[i%6],600) for i,s in enumerate(tech)))
save('connect',155,header('05 / PROFESSIONAL NETWORK','Let’s connect')+t(34,106,'Open to learning, collaboration and meaningful projects.',18,'#b4c2e0')+t(34,133,'github.com/Bushr-Afridi7',17,'#ff8479',600)+photo('victory-portrait.jpg',745,15,120,125,'contactPhoto'))
def request(url, data=None):
 headers={'Accept':'application/vnd.github+json','User-Agent':'Bushra-profile-builder'}; token=os.getenv('GITHUB_TOKEN');
 if token:headers['Authorization']='Bearer '+token
 if data:headers['Content-Type']='application/json'
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers,data=json.dumps(data).encode() if data else None),timeout=25) as r:return json.load(r)
repos=None; days=None; langs={}; followers=None
if '--live' in __import__('sys').argv:
 try:
  profile=request('https://api.github.com/users/'+USER); followers=profile['followers']; repos=[]
  for page in range(1,11):
   batch=request(f'https://api.github.com/users/{USER}/repos?per_page=100&page={page}'); repos+=batch
   if len(batch)<100:break
  for repo in repos:
   if not repo['fork'] and repo['name'] not in ['Bushra-profile',USER]:
    for k,v in request(repo['languages_url']).items():langs[k]=langs.get(k,0)+v
 except Exception as e:raise RuntimeError('REST data unavailable') from e
 try:
  q='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
  res=request('https://api.github.com/graphql',{'query':q,'variables':{'login':USER}}); days=[d for w in res['data']['user']['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays']]
 except Exception as e:raise RuntimeError('Calendar unavailable') from e
metrics=[('Repositories',len(repos) if repos is not None else '—'),('Stars',sum(r['stargazers_count'] for r in repos) if repos is not None else '—'),('Followers',followers if followers is not None else '—'),('Contributions',sum(d['contributionCount'] for d in days) if days else '—')]
b=header('03 / DEVELOPER IDENTITY','GitHub Statistics')+'<g id="identityCard">'+rect(30,93,226,270,'#22182e','#a64d68')+'<path d="M120 76L140 120 160 76" stroke="#f44e68" stroke-width="9" fill="none"/>'+photo('victory-portrait.jpg',56,125,174,169,'idPhoto')+t(58,310,'BUSHRA AFRIDI',20,'#ff8d89',700)+t(58,334,'Developer • AI / ML',15,'#c1ccea')+'</g>'
for i,(k,v) in enumerate(metrics):
 x=276+(i%2)*296;y=92+(i//2)*74;b+=rect(x,y,280,64)+t(x+13,y+23,k,15,'#aebfdf')+t(x+13,y+51,v,26,C[i],700)
b+=t(278,264,'Language breakdown',17,'#e5ebff',700)
if langs:
 for i,(k,v) in enumerate(sorted(langs.items(),key=lambda a:-a[1])[:4]):
  y=280+i*21;b+=t(278,y+12,k,12)+rect(410,y,400,11,'#101827','#27334e',3)+f'<rect x="410" y="{y}" width="{400*v/sum(langs.values()):.2f}" height="11" rx="3" fill="{C[i]}"/>'
else:b+=t(278,303,'Live data not available. Run dashboard workflow.',15,'#aebfdf')
save('ninja-id',390,b)
b=header('04 / CONTRIBUTION VILLAGE','Contribution Activity')
if days:
 for i,d in enumerate(days):
  week=i//7;day=i%7;x=65+week*13+day*6;y=250-week*2+day*8;h=min(65,5*d['contributionCount']); col='#3a2949' if not h else '#f47b9c';b+=f'<path d="M{x} {y-h}l11 -4 6 5 -11 4z" fill="{col}"/><path d="M{x} {y-h}v{h}l6 5v{-h}z" fill="#713257"/><path d="M{x+6} {y-h+5}v{h}l11 -4v{-h}z" fill="#ac4879"/>'
 b+=t(32,330,'Actual GitHub contribution calendar • last 12 months',15,'#aebfdf')
else:b+=t(32,150,'Contribution data not available. Run dashboard workflow.',19,'#b3c5e6')+t(32,185,'No illustrative contribution counts are shown.',16,'#a3b2d4')
save('contribution-village',355,b)
# Separate language donut and activity radar (measured counts, not proficiency).
b=header('03B / DEVELOPER ANALYTICS','Languages & activity')
b+=rect(30,85,410,235)+rect(460,85,410,235)
b+=t(50,112,'Repository language mix',18,'#ffad94',700)+t(480,112,'Contribution rhythm',18,'#ffad94',700)
if langs:
 total=sum(langs.values()); offset=0; circumference=2*math.pi*65
 b+='<circle cx="135" cy="210" r="65" fill="none" stroke="#30233d" stroke-width="22"/>'
 items=sorted(langs.items(),key=lambda kv:-kv[1]); items=items[:5]+([('Other',sum(v for _,v in items[5:]))] if len(items)>5 else [])
 for i,(k,v) in enumerate(items):
  length=circumference*v/total
  b+=f'<circle cx="135" cy="210" r="65" fill="none" stroke="{C[i]}" stroke-width="22" stroke-dasharray="{length} {circumference-length}" stroke-dashoffset="{-offset}" transform="rotate(-90 135 210)"/>'
  offset+=length; b+=t(225,150+25*i,f'{k}: {100*v/total:.1f}%',14,C[i])
else:b+=t(50,190,'Language data pending',16)
if days:
 counts=[0]*7
 for d in days:counts[datetime.date.fromisoformat(d['date']).weekday()]+=d['contributionCount']
 cx,cy,R=665,214,75
 def pt(i,r):return f'{cx+math.sin(i*2*math.pi/7)*r:.1f},{cy-math.cos(i*2*math.pi/7)*r:.1f}'
 for frac in (.33,.66,1):b+=f'<polygon points="{" ".join(pt(i,R*frac) for i in range(7))}" fill="none" stroke="#67435e"/>'
 for i,k in enumerate(['Mon','Tue','Wed','Thu','Fri','Sat','Sun']):
  x,y=map(float,pt(i,95).split(','));b+=f'<line x1="{cx}" y1="{cy}" x2="{pt(i,R).split(",")[0]}" y2="{pt(i,R).split(",")[1]}" stroke="#67435e"/>'+t(x-13,y,k,12)
 b+=f'<polygon points="{" ".join(pt(i,R*v/max(1,max(counts))) for i,v in enumerate(counts))}" fill="#ef476f" fill-opacity=".28" stroke="#ff876e" stroke-width="2"/>'
else:b+=t(480,190,'Contribution data pending',16)
save('analytics',340,b)
