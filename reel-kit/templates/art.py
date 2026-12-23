import sys,json,math,wave,re
from pathlib import Path
import os
sys.path.insert(0,str(Path(os.environ['ASCEL_KIT'])/'scripts'))
from ascel import *
from scipy.signal import butter,sosfilt
for d in ['cards','words','final']:Path(d).mkdir(exist_ok=True)
words=[w for w in json.load(open('take0.json')) if '[' not in w['text'] and ']' not in w['text']]
for w in words:w['frame']=round(max(0,w['start']-.025)*30)+1
words[0]['frame']=1
nav='#131D35';sky2='#ABE6FF';rose='#FF5E66';yellow='#FFDC4C';purple='#6754C5';light='#F7F6EE'
def label(p,x,y,s,k,col=white,font=bold):
 d=ImageDraw.Draw(p);fn=ft(k,font)
 l,t,r,b=d.textbbox((0,0),s,font=fn)
 d.text((round(x-(l+r)/2),round(y-(t+b)/2)),s,font=fn,fill=col)
def pill(p,x,y,w,h,s,k,fill,fg):
 a=card(w,h,fill,h//2)
 label(a,w/2,h/2,s,k,fg)
 put(p,a,x,y)

starts=json.load(open('starts.json'))
ids=list(range(len(starts)))
brief=json.loads(Path('brief.json').read_text('utf8'))
def fitted(pic,x,y,value,size,color,width):
 while size>14 and ft(size,bold).getlength(value)>width:size-=1
 label(pic,x,y,value,size,color)
for j,(_,icon,heading,title,detail) in enumerate(brief['scenes']):
 pic=card(820,288,nav,35,sky)
 art=Image.open(Path(__file__).parent/'icons'/f'{icon}.png').convert('RGBA')
 pic.alpha_composite(art,(34,36))
 fitted(pic,518,53,heading.upper(),30,sky2,490)
 fitted(pic,518,135,title,50,white,498)
 fitted(pic,518,220,detail,32,mint if j>=len(ids)//2 else yellow,490)
 pic.save(f'cards/{j:02}.png')

for n in range(12):
 p=transparent(1080,1920);d=ImageDraw.Draw(p)
 for i,c in enumerate([ink,'#5980A6',sky]):
  x=-890+n*224+i*108
  d.polygon([(x+520,0),(x+640,0),(x+120,1920),(x,1920)],c)
 p.save(f'cards/w{n}.png')
logo=card(368,88,ink,34)
put(logo,brand,51,44,61/brand.width)
label(logo,211,43,'Ascelstack',47,white,'georgia')
logo.save('mark.png')
for i,w in enumerate(words):
 t=w['text']
 p=transparent(1080,244);d=ImageDraw.Draw(p)
 tokens=t.split(); rows=[t]
 if ft(55,bold).getlength(t)>720:
  cut=min(range(1,len(tokens)),key=lambda i:abs(len(' '.join(tokens[:i]))-len(' '.join(tokens[i:]))))
  rows=[' '.join(tokens[:cut]),' '.join(tokens[cut:])]
 size=55
 while max(ft(size,bold).getlength(row) for row in rows)>720:size-=1
 font=ft(size,bold)
 width=int(max(font.getlength(row) for row in rows))+60
 height=len(rows)*65+24
 d.rounded_rectangle((540-width//2,122-height//2,540+width//2,122+height//2),radius=24,fill=(14,24,40,244))
 for row_index,row in enumerate(rows):
  label(p,540,122+(row_index-(len(rows)-1)/2)*65,row,size,white)
 p.save('words/%02d.png'%i)
Path('timing.json').write_text(json.dumps(dict(words=words,starts=starts,ids=ids)))

def saveaudio(file,a):
 with wave.open(file,'wb') as f:
  f.setparams((2,2,48000,0,'NONE',''));f.writeframes((np.clip(a,-1,1)*32765).astype('<i2').tobytes())
N=brief['frames']*1600
v=pcm('voice.wav');mix=np.zeros((N,2));mix[:len(v)]=norm(v,.151)
music=np.zeros((N,2));fx=music.copy()
rng=np.random.default_rng(8)
def place(track,t,buf,pan=.5):
 if not 0<=t<N/48000:return
 k=round(t*48000);a=buf[:max(0,N-k)]
 track[k:k+len(a)]+=a[:,None]*[1.5-pan,.5+pan]
beat=60/138
for i in range(115):
 t=i*beat/2
 if t>N/48000-.01:break
 u=np.arange(14800)/48000
 if i%8 in [0,3,4,6]:
  place(music,t,.093*np.exp(-15*u)*np.sin(2*pi*(54*u-2.1*np.exp(-42*u))))
 if i%4==2:place(music,t,.025*rng.normal(size=len(u))*np.exp(-28*u))
 place(music,t,.016*np.diff(rng.normal(size=len(u)+1))*np.exp(-89*u),.75 if i%2 else .3)
 hz=[196,164.81,130.81,146.83][i//8%4]
 if i%8 in [0,3,6]:
  place(music,t,.047*np.sin(pi*hz*u)*np.exp(-8*u))
 if i%8 in [1,2,5,7]:
  h=hz*[2,3,4,3][i%8//2];place(music,t,.037*np.exp(-17*u)*(np.sin(2*pi*h*u)+.28*np.sin(4*pi*h*u)),.33+.31*(i%2))
for j,cut in enumerate(starts[1:]):
 u=np.arange(10080)/48000
 noise=sosfilt(butter(2,[420,4000],fs=48000,btype='band',output='sos'),rng.normal(size=len(u)))
 place(fx,cut-.096,noise*.043*np.sin(pi*u/.21)**3,.3 if j%2 else .7)
for t,hz in [(0,800),(4,990),(5.47,480),(6.16,220),(6.29,158),(11.5,600),(13.2,770),(14.52,950),(14.66,1230),(19.1,550)]:
 u=np.arange(9200)/48000;place(fx,t,.112*np.sin(2*pi*hz*u)*np.exp(-26*u))
music[-15500:]*=np.linspace(1,0,15500)[:,None]
saveaudio('beat.wav',music);saveaudio('cues.wav',fx)
saveaudio('narration.wav',mix)
saveaudio('mix.wav',mix+music*.55+fx*.55)


