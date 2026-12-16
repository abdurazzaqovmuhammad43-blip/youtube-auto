import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=json.load(open('cues.json'));C=D['cues'];v,_=sf.read('vo.wav');v=resample_poly(v,2,1);sr=48000;o=v.copy();r=np.random.default_rng(1)
def add(t,x):
    i=int(t*sr);x=x[:len(o)-i];o[i:i+len(x)]+=x
def T(d):return np.arange(int(d*sr))/sr
def pop(f=520):
    t=T(.12);return .16*np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*38)
t=T(.3);add(1.5,.5*np.sin(2*np.pi*(60*t+3*(1-np.exp(-t*30))))*np.exp(-t*16)+.12*r.normal(size=len(t))*np.exp(-t*70))
a,b=C[4]['a'],C[4]['b']-.1
for n in range(0,38,2):
    t=T(.02);add(a+(b-a)*n/38,.035*r.normal(size=len(t))*np.exp(-t*260))
add(C[4]['b']+.2,pop(700))
L=C[5]['b']-C[5]['a']
for j,q in enumerate((.36,.60,.76)):add(C[5]['a']+L*q,pop(440+90*j))
add(C[6]['a']+.1,pop(620));add(C[7]['a']+.1,pop(480));add(C[8]['a']-.1,pop(380))
sf.write('mix.wav',o/max(1,abs(o).max()/.95),sr)
