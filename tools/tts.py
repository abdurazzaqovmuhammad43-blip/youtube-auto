"""python3 tools/tts.py <video dir>: script.json -> build/vo.wav + build/cues.json"""
import sys,json,pathlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
R=pathlib.Path(__file__).resolve().parent.parent;d=pathlib.Path(sys.argv[1]);(d/'build').mkdir(exist_ok=True)
S=json.load(open(d/'script.json'))
k=Kokoro(str(R/'.cache/kokoro-v1.0.int8.onnx'),str(R/'.cache/voices-v1.0.bin'))
sr=24000;t=.15;out=[np.zeros(int(t*sr))];cues=[]
for l in S['lines']:
    a,sr=k.create(l.get('say',l['x']),voice=S.get('voice','am_michael'),speed=S.get('speed',1.08),lang='en-us')
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1500];n=len(a)/sr;g=int(l.get('gap',.25)*sr)
    cues.append(dict(s=l['s'],x=l['x'],a=round(t,3),b=round(t+n,3)));out+=[a,np.zeros(g)];t+=n+g/sr
v=np.concatenate(out);v=v/abs(v).max()*.85;sf.write(d/'build/vo.wav',v,sr)
json.dump(dict(dur=len(v)/sr,cues=cues),open(d/'build/cues.json','w'),indent=1)
print('duration %.1fs'%(len(v)/sr));[print(i,c) for i,c in enumerate(cues)]
