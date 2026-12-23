from pathlib import Path
import os
from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf,json
k=Kokoro(str(Path(os.environ['ASCEL_MODELS'])/'kokoro-v1.0.int8.onnx'),str(Path(os.environ['ASCEL_MODELS'])/'voices-v1.0.bin'))
lines=[row[0] for row in json.load(open('brief.json',encoding='utf8'))['scenes']]
a=[];w=[];starts=[]
for l in lines:
 x,r,ts=k.create_timed(l,os.environ.get('ASCEL_VOICE','am_fenrir'),speed=1.07,sentence_pause=.1,clause_pause=.07)
 t=sum(map(len,a))/r; starts.append(round(t,3));print(t,l,len(x)/r,ts[:1])
 weights=[len(s.strip('.,?'))**.7 for s in l.split()]
 for i,s in enumerate(l.split()):w.append(dict(text=s,start=t+len(x)/r*sum(weights[:i])/sum(weights)))
 a.extend([x,np.zeros(1950)])
sf.write('voice.wav',np.concatenate(a),r)
json.dump(w,open('take0.json','w'));json.dump(starts,open('starts.json','w'))
