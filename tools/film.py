"""python3 tools/film.py <video dir> test 0 1.5 7   -> build/sheet.png
   python3 tools/film.py <video dir> full          -> video.mp4
page.html must define window.render(t) and read the timings from __D__."""
import sys,json,subprocess,pathlib,shutil,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
d=pathlib.Path(sys.argv[1]).resolve();b=d/'build';D=json.load(open(b/'cues.json'));C=D['cues']
(b/'p.html').write_text((d/'page.html').read_text().replace('__D__',json.dumps(D)))
exe=next((shutil.which(x) for x in('google-chrome','chromium','chromium-browser') if shutil.which(x)),None)
def mix():
    v,_=sf.read(b/'vo.wav');v=resample_poly(v,2,1);sr=48000;o=v.copy();r=np.random.default_rng(1);T=lambda x:np.arange(int(x*sr))/sr
    def add(t,x):
        i=int(t*sr)
        if 0<=i<len(o):x=x[:len(o)-i];o[i:i+len(x)]+=x
    for e in json.load(open(d/'sfx.json')) if (d/'sfx.json').exists() else []:
        c=C[e['cue']];t0=c['a']+(c['b']-c['a'])*e.get('at',0)+e.get('plus',0)
        if e['type']=='pop':t=T(.12);add(t0,.16*np.sin(2*np.pi*(e.get('f',520)*t+900*t*t))*np.exp(-t*38))
        if e['type']=='thud':t=T(.3);add(t0,.5*np.sin(2*np.pi*(60*t+3*(1-np.exp(-t*30))))*np.exp(-t*16)+.12*r.normal(size=len(t))*np.exp(-t*70))
        if e['type']=='typing':
            for n in range(e.get('n',19)):t=T(.02);add(t0+(c['b']-c['a'])*n/e.get('n',19),.035*r.normal(size=len(t))*np.exp(-t*260))
    sf.write(b/'mix.wav',o/max(1,abs(o).max()/.95),sr)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);g=br.new_page(viewport=dict(width=1080,height=1920));g.goto(f'file://{b}/p.html');g.evaluate('document.fonts.ready.then(()=>1)')
    if sys.argv[2]=='test':
        ts=sys.argv[3:]
        for i,t in enumerate(ts):g.evaluate(f'render({t})');g.screenshot(path=b/f't{i}.jpg',type='jpeg',quality=88)
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(b/'t%d.jpg'),'-vf',f'scale=360:-1,tile=4x{-(-len(ts)//4)}','-frames:v','1',str(b/'sheet.png')],check=True);print(b/'sheet.png')
    else:
        f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 {b}/v.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(int(D['dur']*30)):g.evaluate(f'render({n/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;mix()
        subprocess.run(f'ffmpeg -v error -y -i {b}/v.mp4 -i {b}/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart {d}/video.mp4'.split(),check=True);print(d/'video.mp4')
