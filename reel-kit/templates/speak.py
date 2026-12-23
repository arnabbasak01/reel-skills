from pathlib import Path
import os
from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf,json
k=Kokoro(str(Path(os.environ['ASCEL_MODELS'])/'kokoro-v1.0.int8.onnx'),str(Path(os.environ['ASCEL_MODELS'])/'voices-v1.0.bin'))
lines=[row[0] for row in json.load(open('brief.json',encoding='utf8'))['scenes']]
samples, captions, starts = [], [], []
elapsed = 0
for line in lines:
    speech, rate, _ = k.create_timed(line, os.environ.get('ASCEL_VOICE', 'af_heart'),
                                     speed=.88, sentence_pause=.1, clause_pause=.07)
    start = elapsed / rate
    starts.append(start)
    captions.append(dict(text=line, start=start))
    pause = np.zeros(round(.60 * rate))
    samples.extend([speech, pause])
    elapsed += len(speech) + len(pause)
sf.write('voice.wav', np.concatenate(samples), rate)
Path('take0.json').write_text(json.dumps(captions), encoding='utf8')
Path('starts.json').write_text(json.dumps(starts), encoding='utf8')
