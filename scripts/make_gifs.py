from PIL import Image,ImageDraw
from pathlib import Path
import math
A=Path(__file__).resolve().parents[1]/'assets'
S=3
def character(draw,x,y,i,color,run=False):
 def p(a,b):return (int((x+a)*S),int((y+b)*S))
 def ellipse(a,b,c,d,fill):draw.ellipse([p(a,b),p(c,d)],fill=fill)
 def poly(coords,fill):draw.polygon([p(*a) for a in coords],fill=fill)
 def line(coords,fill,w):draw.line([p(*a) for a in coords],fill=fill,width=w*S)
 swing=math.sin(i*math.pi/4)*8
 ellipse(-21,43,21,48,'#161a30');poly([(-15,15),(-22,34),(-8,36),(0,28),(8,36),(22,34),(15,15)],color)
 line([(-8,32),(-10+swing,43)],'#303048',6);line([(8,32),(10-swing,43)],'#303048',6)
 line([(-14,18),(-22,25+swing/2)],color,7);line([(14,18),(22,25-swing/2)],color,7)
 ellipse(-23,-27,23,20,'#242137');ellipse(-18,-19,18,17,'#f4bca8');poly([(-20,-12),(-18,-24),(0,-28),(19,-23),(20,-9),(8,-16),(2,-8),(-4,-17),(-12,-9)],'#242137')
 line([(-20,-19),(20,-19)],'#68738d',6);line([(-6,-19),(6,-19)],'#c7d0df',6)
 ellipse(-10,-5,-5,2,'#74364d');ellipse(5,-5,10,2,'#74364d');line([(-3,9),(0,10),(3,9)],'#a36169',1)
 if run:ellipse(20,14,31,25,'#58caff');ellipse(23,17,28,22,'#e4f7ff')
for name,w,kind in [('team-dance',260,'team'),('energy-run',150,'run'),('chibi-walk',90,'walk')]:
 frames=[]
 for i in range(16):
  im=Image.new('RGBA',(w*S,95*S),(0,0,0,0));d=ImageDraw.Draw(im)
  if kind=='team':
   for j,c in enumerate(['#ec7953','#627bad','#e64b69']):character(d,65+j*65,43+math.sin((i+j)*math.pi/4)*5,i+j,c)
  else:character(d,w/2+math.sin(i*math.pi/8)*(18 if kind=='run' else 9),43+math.sin(i*math.pi/4)*3,i,'#e64b69',kind=='run')
  im=im.resize((w,95),Image.Resampling.LANCZOS); frames.append(im)
 frames[0].save(A/(name+'.gif'),save_all=True,append_images=frames[1:],duration=95,loop=0,disposal=2)
