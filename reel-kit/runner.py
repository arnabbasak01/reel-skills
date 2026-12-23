"""Render one plain-text reel brief on the existing Ascelstack Windows workstation."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid
import wave

KIT = Path(__file__).resolve().parent
EPISODES = Path(os.environ.get('ASCEL_WORK', KIT/'../renders')).resolve()
BIN = Path(os.environ.get('ASCEL_BIN', Path(sys.executable).parent.parent/'Lib/site-packages/static_ffmpeg/bin/win32'))
FF = Path(os.environ.get('ASCEL_FFMPEG', str(BIN/'ffmpeg.exe')))
PROBE = Path(os.environ.get('ASCEL_FFPROBE', str(BIN/'ffprobe.exe')))
VOICE = Path(os.environ.get('ASCEL_PYTHON', sys.executable))
DOWNLOADER = Path(os.environ.get('ASCEL_YTDLP', str(VOICE.with_name('yt-dlp.exe'))))
BLENDER = Path(os.environ.get('ASCEL_BLENDER', 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'))
TEMPLATES = Path(os.environ.get('ASCEL_TEMPLATES', KIT/'templates'))
BASE = KIT
CACHE = BASE/'cache'
EXPORT = Path(os.environ.get('ASCEL_EXPORT', str(Path.home()/'Downloads')))
SOURCES = ['84dQ2P26AyA', 'Ckf1HudvaKw']

def parse(raw):
    lines = [s.strip() for s in raw.strip().splitlines() if s.strip() and not s.startswith('~~~') and not s.startswith(chr(96)*3)]
    if not 8 <= len(lines) <= 13:
        raise ValueError('Expected a cover title, Instagram caption and 6–11 scene rows.')
    title, caption, *rows = lines
    if len(title)>40 or '|' in title:
        raise ValueError('Use a cover title of 40 characters or fewer.')
    scenes = [[s.strip() for s in row.split('|')] for row in rows]
    icons = {f.stem for f in (TEMPLATES/'icons').glob('*.png')}
    for n,row in enumerate(scenes,1):
        if len(row)!=5 or not all(row) or row[1] not in icons:
            raise ValueError(f'Check scene {n}: speech | icon | label | headline | detail.')
        if any(len(v)>limit for v,limit in zip(row[2:],(30,32,42))):
            raise ValueError(f'Shorten card text on scene {n}.')
    return dict(title=title, caption=caption, scenes=scenes)

def run(args, cwd, log, env):
    with log.open('ab') as out:
        result = subprocess.run([str(a) for a in args],cwd=cwd,env=env,stdout=out,stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f'{Path(args[0]).name} failed. See {log}')

def probe(path):
    return json.loads(subprocess.check_output([str(PROBE),'-v','error','-show_streams','-show_format','-of','json',str(path)]))

def gameplay(work, log, env, seconds):
    if env.get('ASCEL_GAME_CLIP'):
        source=Path(env['ASCEL_GAME_CLIP']).resolve(strict=True)
        if not env.get('ASCEL_GAME_CREDIT') or float(probe(source)['format']['duration'])<seconds:
            raise ValueError('External footage needs a complete credit and sufficient duration.')
        run([FF,'-v','error','-y','-i',source,'-t',seconds,'-vf','fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1','-an','-c:v','libx264','-threads','6','-preset','veryfast','-crf','18','course.mp4'],work,log,env)
        return None,0,None
    # The original two reels used earlier portions. Start at four minutes.
    # A 96-second cache holds three distinct 32-second windows.
    pending = []
    for group in range(6):
        base = 240 + group*96
        for video in SOURCES:
            source = CACHE/f'{video}-{base}.mp4'
            for offset in (0,32,64):
                claim = CACHE/f'{video}-{base+offset}.used'
                if not claim.exists():
                    pending.append((source,video,base,offset,claim))
    # Prefer unused local material. Fetch on demand when it runs out.
    pending.sort(key=lambda entry: not entry[0].exists())
    failed=set()
    for source,video,base,offset,claim in pending:
        if source in failed: continue
        try: claim.mkdir()
        except FileExistsError: continue
        try:
            if not source.exists():
                fresh=work/'download.mp4'
                fresh.unlink(missing_ok=True)
                run([DOWNLOADER,'--no-playlist','--ffmpeg-location',FF,'-f','bestvideo[protocol^=m3u8][width>=1080][height>=1080]/bestvideo[width>=1080][height>=1080]','--download-sections',f'*{base}-{base+96}','--force-keyframes-at-cuts','-o',fresh,'https://www.youtube.com/watch?v='+video],work,log,env)
                os.replace(fresh,source)
            metadata=probe(source)
            if not any(stream.get('width',0)>=1080 and stream.get('height',0)>=1080 for stream in metadata['streams']):
                failed.add(source)
                claim.rmdir()
                continue
            if float(metadata['format']['duration'])<offset+seconds:
                claim.rmdir()
                continue
            run([FF,'-v','error','-y','-ss',offset,'-i',source,'-t',seconds,'-vf','fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1','-an','-c:v','libx264','-threads','6','-preset','veryfast','-crf','18','course.mp4'],work,log,env)
            return video,base+offset,claim
        except (RuntimeError,subprocess.CalledProcessError):
            claim.rmdir()
            failed.add(source)
            if len(failed)>=2:break
    raise RuntimeError(f'No usable fresh gameplay window. Check network or add another cleared source. See {log}')

def render(brief):
    slug=re.sub('[^a-z0-9]+','-',brief['title'].lower()).strip('-')[:48] or 'reel'
    work=EPISODES/(slug+'-'+uuid.uuid4().hex[:8])
    work.mkdir(parents=True)
    CACHE.mkdir(parents=True,exist_ok=True)
    log=work/'production.log'
    env=dict(os.environ,ASCEL_KIT=str(KIT),ASCEL_FFMPEG=str(FF),ASCEL_MODELS=os.environ.get('ASCEL_MODELS',str(KIT/'models')),ASCEL_EPISODE=str(work),PYTHONUTF8='1')
    def call(*args):run(args,work,log,env)
    def save(): (work/'brief.json').write_text(json.dumps(brief,ensure_ascii=False),'utf8')
    save()
    call(VOICE,TEMPLATES/'speak.py')
    with wave.open(str(work/'voice.wav')) as audio:
        frames=math.ceil((audio.getnframes()/audio.getframerate()+.35)*30)
    if frames>=899: raise ValueError('Narration exceeds the reel limit. Shorten the spoken lines.')
    brief['frames']=frames
    save()
    video,start,claim=gameplay(work,log,env,frames/30+.1)
    try:
        call(sys.executable,TEMPLATES/'art.py')
        call(BLENDER,'-b','-t','6','--python-exit-code','1','-P',TEMPLATES/'edit.py')
        final=work/'final'
        mp4=final/('Ascelstack-'+slug+'.mp4')
        call(FF,'-v','error','-y','-i','render.mp4','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=8','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart',mp4)
        info=probe(mp4)
        if not (abs(float(info['format']['duration'])-frames/30)<.15 and float(info['format']['duration'])<30 and any(s.get('width')==1080 and s.get('height')==1920 for s in info['streams']) and any(s['codec_type']=='audio' for s in info['streams'])):
            raise RuntimeError('Export failed duration, audio or geometry check.')
        call(FF,'-v','error','-y','-ss','.7'.zfill(3),'-i',mp4,'-frames:v','1','sample.png')
        call(sys.executable,TEMPLATES/'cover.py')
        shutil.copy2(work/'cropcheck.jpg',final/'crop-preview.jpg')
        call(FF,'-v','error','-y','-i',mp4,'-vf','fps=1/2,scale=144:256,tile=5x3','-frames:v','1',final/'contact-sheet.jpg')
        credit=f'Roblox gameplay by OrbitalNCG + https://www.youtube.com/watch?v={video} • Excerpt edited with narration, graphics and audio.'
        if claim is None: credit=env['ASCEL_GAME_CREDIT']
        (final/'caption_instagram.txt').write_text(brief['caption']+'\n\n'+credit+'\n','utf8')
        dest=EXPORT/('Ascelstack-'+work.name)
        shutil.copytree(final,dest)
        if claim is not None: (claim/'episode.txt').write_text(work.name,'utf8')
    except Exception:
        if claim is not None and not (claim/'episode.txt').exists():claim.rmdir()
        raise
    print(f'{frames/30:.1f}s | {dest/mp4.name}\nCover, caption and crop previews: {dest}')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('brief',nargs='?')
    parser.add_argument('--clipboard',action='store_true')
    args=parser.parse_args()
    try:
        if args.clipboard:
            import tkinter
            root=tkinter.Tk()
            root.withdraw()
            raw=root.clipboard_get()
            root.destroy()
        else: raw=Path(args.brief).read_text('utf-8-sig')
        render(parse(raw))
    except Exception as error:
        sys.exit(str(error))

