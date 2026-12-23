from artwork import *
import os, subprocess as sp
SR=48000
def require(value,message):
 if not value: raise ValueError(message)
def call(*args):
 return sp.check_output([os.environ.get('ASCEL_FFMPEG','ffmpeg'),'-v','error','-nostdin',*map(str,args)])

def pcm(path,seconds=None):
    args=[] if seconds is None else ['-t',str(seconds)]
    buf=call('-i',Path(path).resolve(strict=True),*args,'-map','0:a:0','-ar',SR,'-ac',2,'-f','f32le','-')
    return np.frombuffer(buf,np.float32).reshape(-1,2)
def norm(x,rms):
    mean=np.sqrt(np.mean(x*x))
    require(mean>1e-6,'Source is silent. Check the audio track.')
    return x.astype(float)*rms/mean
