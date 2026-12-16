import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../kokoro-v1.0.int8.onnx','../voices-v1.0.bin')
L=[(0,"Your AI gives vague answers because it's guessing."),
(1,"Ask for an email to your boss, and you get this."),
(1,"Polite, empty, useless."),
(2,"So add one line."),
(2,"Before you answer, ask me three questions."),
(3,"Now it stops guessing, and asks what you need, by when, and in what tone."),
(4,"You reply in ten seconds."),
(4,"And this time, the email says something."),
(5,"Save that line, and add it to your next big request.")]
gap={0:.25,1:.18,2:.35,3:.2,4:.45,5:.35,6:.25,7:.5,8:.9}
sr=24000;t=.15;out=[np.zeros(int(t*sr))];cues=[]
for i,(s,x) in enumerate(L):
    a,sr=k.create(x,voice='am_michael',speed=1.08,lang='en-us')
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
    d=len(a)/sr;cues.append(dict(s=s,x=x,a=round(t,3),b=round(t+d,3)))
    out+=[a,np.zeros(int(gap[i]*sr))];t+=d+int(gap[i]*sr)/sr
v=np.concatenate(out);v=v/abs(v).max()*.85;sf.write('vo.wav',v,sr)
json.dump(dict(dur=len(v)/sr,cues=cues),open('cues.json','w'),indent=0);print(len(v)/sr);[print(c) for c in cues]
