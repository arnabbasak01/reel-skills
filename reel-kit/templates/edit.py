import bpy as b,json
from pathlib import Path
import os
root=Path(os.environ['ASCEL_EPISODE'])
brief=json.loads((root/'brief.json').read_text('utf8'))
frames=brief['frames']
wipe=round(json.loads((root/'starts.json').read_text())[len(brief['scenes'])//2]*30)-5
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name=brief['title']
r=s.render;r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=100;r.fps=30
r.use_sequencer=True
s.frame_start=1;s.frame_end=frames
s.view_settings.view_transform='Standard'
ed=s.sequence_editor_create();strips=ed.strips
movie=strips.new_movie(os.environ.get('ASCEL_GAME_LABEL','OrbitalNCG + | Roblox'),str(root/'course.mp4'),1,1)
print('BG',movie.frame_duration,movie.transform.scale_x)
def img(n,path,channel,f,end,x=0,y=0):
 a=strips.new_image(n,str(root/path),channel,f)
 a.frame_final_duration=end-f
 a.blend_type='ALPHA_OVER'
 a.transform.offset_x=x;a.transform.offset_y=y
 return a
def motion(t,i,x,z):
 t.offset_x=x;t.scale_x=t.scale_y=z
 for key in ['scale_x','scale_y','offset_x']:t.keyframe_insert(key,frame=i)
info=json.loads((root/'timing.json').read_text('utf8'))
starts=[round(t*30)+1 for t in info['starts']]+[(frames+1)]
for j,(f,end,k) in enumerate(zip(starts,starts[1:],info['ids'])):
 a=img('Scene %02d'%j,f'cards/{k:02}.png',2,f,end,-20,190)
 t=a.transform
 motion(t,f,(-24 if j%2 else 24),.89)
 motion(t,f+5,0,.945)
 motion(t,end-1,0,1.017)
 s.timeline_markers.new('Card %02d'%(j+1),frame=f)
img('Ascelstack','mark.png',9,1,(frames+1),-16,445)
for n in range(12):img('Layered A',f'cards/w{n}.png',8,wipe+n,wipe+1+n)
words=info['words']
for i,w in enumerate(words):
 start=w['frame'];end=words[i+1]['frame'] if i<len(words)-1 else (frames+1)
 a=img(w['text'],f'words/{i:02}.png',3,start,end,0,-65)
 motion(a.transform,start,0,.93)
 motion(a.transform,min(start+2,end-1),0,1)
for k,file in enumerate(['voice.wav','beat.wav','cues.wav']):
 a=strips.new_sound(file,str(root/file),k+5,1)
 a.volume=[1.0,.56,.68][k]
r.image_settings.media_type='VIDEO'
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='HIGH'
r.ffmpeg.ffmpeg_preset='REALTIME';r.ffmpeg.audio_codec='AAC';r.ffmpeg.audio_bitrate=256
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.type='SEQUENCE_EDITOR'
  area.spaces.active.view_type='SEQUENCER_PREVIEW'
s.frame_set(21)
b.context.preferences.filepaths.save_version=0
r.filepath=str(root/'render.mp4')
b.ops.wm.save_as_mainfile(filepath=str(root/'Reel.blend'),relative_remap=True)
b.ops.file.make_paths_relative()
r.filepath='//render.mp4'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Reel.blend'))
b.ops.render.render(animation=True)


