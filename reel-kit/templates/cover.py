from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Image.open('sample.png').convert('RGB')
d=ImageDraw.Draw(p); d.rounded_rectangle((146,950,910,1122),38,fill='#1D2D3D')
f=ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf',61)
import json
title=json.loads(Path('brief.json').read_text('utf8'))['title'].upper()
size=61
while f.getlength(title)>720:
 size-=1
 f=ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf',size)
d.text((528,1032),title,anchor='mm',font=f,fill='#F2F2F3')
p.save('final/Cover.jpg',quality=95)
img=Image.open('sample.png').convert('RGB')
sheet=Image.new('RGB',(648,384),'#111827')
for i,h in enumerate([1920,1350,1080]):
 crop=img.crop((0,(1920-h)//2,1080,(1920+h)//2))
 crop.thumbnail((216,384))
 sheet.paste(crop,(i*216,(384-crop.height)//2))
sheet.save('cropcheck.jpg')


