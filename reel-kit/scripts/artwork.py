"""Ascelstack artwork primitives used by custom episode scenes."""
from pathlib import Path
from functools import lru_cache
import math, random
from math import sin,cos,pi,exp
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np
W=1080;H=1920;split=796
brand=Image.open(Path(__file__).resolve().parent.parent/'assets/mark-light.png').convert('RGBA')
@lru_cache(None)
def ft(s,f):return ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',s)
def say(im,pos,t,n,c='white',f='segoeui',anchor='lm',sw=0):
 d=ImageDraw.Draw(im);fn=ft(n,f);box=d.textbbox(pos,t,font=fn,anchor=anchor)
 assert box[0]>=0 and box[2]<1080,(box,t)
 d.text(pos,t,font=fn,fill=c,anchor=anchor,stroke_width=sw,stroke_fill='#080C0D')
def badge(im):
 im.paste(brand.resize((76,76)),(61,114),brand.resize((76,76)))
 say(im,(150,151),'Ascelstack',49,'#F2F2F3','georgia')
def msg(d,x,y,w,h,right):
 c='#005C4B' if right else '#202E38'
 d.rounded_rectangle((x,y+4,x+w,y+h+4),26,'#080F13');d.rounded_rectangle((x,y,x+w,y+h),26,c)
 if right:d.polygon([(x+w-34,y),(x+w+19,y),(x+w-6,y+37),(x+w-34,y+37)],fill=c)
 else:d.polygon([(x+34,y),(x-19,y),(x+6,y+37),(x+34,y+37)],fill=c)
@lru_cache(None)
def paper():
 im=Image.new('RGB',(W,split),'#0B141A');d=ImageDraw.Draw(im)
 rng=random.Random(7)
 # simple chat wallpaper 
 for row in range(9):
  for col in range(12):
   x=col*104+row%2*48;y=row*100+rng.randrange(-12,18);k=rng.randrange(6);c='#17252F'
   if k==0:
    d.ellipse((x-22,y-22,x+22,y+22),outline=c,width=3);d.arc((x-12,y-9,x+12,y+12),0,180,c,3)
    for u in [-7,7]:d.ellipse((x+u-2,y-8,x+u+2,y-4),fill=c)
   elif k==1:d.line([(x-26,y),(x+17,y-20),(x+2,y+25),(x-5,y+6),(x+17,y-20),(x-5,y+6),(x-26,y)],fill=c,width=3)
   elif k==2:d.rounded_rectangle((x-20,y-15,x+20,y+15),9,outline=c,width=3);d.line((x-13,y,x+13,y),fill=c,width=3)
   elif k==3:d.polygon([(x+math.cos(m*math.pi/5)*[22,11][m%2],y+math.sin(m*math.pi/5)*[22,11][m%2]) for m in range(10)],outline=c,width=3)
   elif k==4:d.ellipse((x-9,y-9,x+9,y+9),outline=c,width=3)
   else:d.line([(x-16,y),(x-6,y+10),(x+18,y-16)],fill=c,width=3)
 return im


ink='#1D2D3D'; sky='#94BCE3'; gold='#FFE167'; mint='#76FBC1'; white='#F2F2F3'
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def pop(t):return 1-cos(max(0,t)*.372)*exp(-.317*max(0,t))
def put(im,pic,x,y,sc=1,ang=0):
 if sc<.02:return
 if sc!=1:pic=pic.resize((round(pic.width*sc),round(pic.height*sc)),Image.Resampling.BICUBIC)
 if ang:pic=pic.rotate(ang,Image.Resampling.BICUBIC,expand=True)
 im.paste(pic,(round(x-pic.width/2),round(y-pic.height/2)),pic)
def transparent(w,h):return Image.new('RGBA',(w,h))
def title(im,right):
 badge(im);say(im,(989,154),right,38,'#C4D7E7','segoeuib','rm')
def gradient(w,h,col):
 p=Image.new('RGB',(1,h))
 for y in range(h):p.putpixel((0,y),tuple(int(np.interp(y/h,[a[0] for a in col],[a[1][k] for a in col])) for k in range(3)))
 return p.resize((w,h))
def txt(p,x,y,t,n,c='white',f='segoeuib'):say(p,(x,y),t,n,c,f,'mm')
def wipe(a,b,t):
 pos=int(-1800+3600*ease(t))
 mask=Image.new('L',(1080,H),0);q=ImageDraw.Draw(mask)
 q.polygon([(0,0),(pos+290,0),(pos-290,H),(0,H)],fill=255) if pos>=290 else q.polygon([(0,0),(pos+290,0),(0,max(0,int(H*(pos+290)/580)))],fill=255) if pos>-290 else None
 a.paste(b,(0,0),mask)
 d=ImageDraw.Draw(a)
 for j,c in enumerate([ink,'#5980A6',sky]):
  x=pos+110*j;d.polygon([(x+288,0),(x+402,0),(x-178,H),(x-292,H)],fill=c)
 a.paste(b.crop((50,104,396,197)),(50,104))
 return a



bold='seguibl';sb='segoeuib';navy='#101C31';red='#FF6860';coral='#FF9184';pale='#D8EBFF';teal='#6EF6CE'
def card(w,h,color,rad=32,edge=None):
 a=transparent(w,h)
 ImageDraw.Draw(a).rounded_rectangle((0,0,w-1,h-1),rad,color,outline=edge,width=3)
 return a
def tag(words,f,c,n,w,h):
 p=card(w,h,c,h//2)
 txt(p,w//2,h//2-4,words,n,f,bold);return p
def back():
 p=gradient(W,H,[(0,(14,26,44)),(.37,(29,54,92)),(.72,(21,44,65)),(1,(10,21,36))])
 d=ImageDraw.Draw(p,'RGBA')
 for j in range(0,1080,45):
  for k in range(0,1920,45):d.ellipse((j-2,k-2,j+2,k+2),(166,200,233,29))
 for j,c in enumerate([(95,160,219,21),(120,177,229,16),(160,204,255,12)]):
  y=1409+j*151
  d.line([(-90,y+377),(540,y),(1170,y+377)],fill=c,width=109)
 return p
bg=back()


