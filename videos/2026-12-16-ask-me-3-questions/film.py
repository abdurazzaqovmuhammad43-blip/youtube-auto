import sys,json,subprocess
from playwright.sync_api import sync_playwright
dur=json.load(open('cues.json'))['dur']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1080,height=1920));g.goto('file:///home/claude/s1/p.html');g.evaluate('document.fonts.ready')
    if sys.argv[1]=='test':
        for i,t in enumerate([0,1.9,7.2,11.4,15.6,19.9,23]):g.evaluate(f'render({t})');g.screenshot(path=f't{i}.jpg',type='jpeg',quality=85)
    else:
        f=subprocess.Popen('ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 v.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(int(dur*30)):g.evaluate(f'render({n/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();print(f.wait())
