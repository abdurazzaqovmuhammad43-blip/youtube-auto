import json
D=json.load(open('cues.json'))
html=r'''<!doctype html><meta charset=utf8><style>
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#FFC93C;overflow:hidden;font-family:"Inter Display",Inter;color:#181829;position:relative}
#cap{position:absolute;left:70px;top:215px;width:900px;font-size:88px;line-height:1.08;font-weight:800;letter-spacing:-2px}
#cap span{display:inline-block;margin-right:.24em}
#win{position:absolute;left:70px;top:620px;width:900px;height:850px;background:#FFFDF6;border-radius:44px;overflow:hidden}
.b{position:absolute;font-size:46px;line-height:1.3;font-weight:500;padding:26px 34px;border-radius:34px}
.u{right:40px;background:#181829;color:#FFFDF6;border-bottom-right-radius:8px;transform-origin:100% 100%}
.a{left:40px;background:#F1EBD9;border-bottom-left-radius:8px;transform-origin:0 100%}
#stamp{position:absolute;left:210px;top:480px;font-size:150px;font-weight:900;color:#FF5C38;border:14px solid #FF5C38;border-radius:24px;padding:0 36px;letter-spacing:2px;background:#FFFDF6}
.mk{background:linear-gradient(#FF5C38,#FF5C38) no-repeat 0 100%/0% 9px;}
#comp{position:absolute;left:40px;top:150px;width:820px;min-height:520px;border:6px solid #181829;border-radius:36px;padding:40px;font-size:58px;line-height:1.28;font-weight:600}
#ln{background:#FFC93C;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:4px 10px;border-radius:10px;font-weight:800}
#send{position:absolute;right:30px;bottom:30px;width:110px;height:110px;border-radius:55px;background:#FF5C38}
#dots i{width:26px;height:26px;border-radius:13px;background:#181829}
#end{position:absolute;left:70px;top:620px;width:900px}
#end .q{background:#181829;color:#FFFDF6;border-radius:44px;padding:64px 56px;font-size:92px;line-height:1.12;font-weight:800;letter-spacing:-2px}
#end .n{margin-top:70px;display:flex;align-items:center;gap:26px;font-size:72px;font-weight:800;letter-spacing:-1px}
</style><div id=cap></div>
<div id=win>
 <div id=s1><div class="b u" style="top:50px">Write an email to my boss.</div>
 <div class="b a" style="top:200px;width:760px">Dear Boss,<br><br><span class=mk>I hope this email finds you well.</span> I am writing to discuss <span class=mk>an important matter</span>. Please let me know <span class=mk>your thoughts at your earliest convenience</span>.<br><br>Kind regards</div><div id=stamp>VAGUE</div></div>
 <div id=s2><div id=comp>Write an email to my boss.<br><br><span id=ln></span><span id=car>|</span></div><div id=send style="right:74px;bottom:214px"><svg viewBox="0 0 110 110"><path d="M55 82V32M34 52L55 30L76 52" fill=none stroke=#FFFDF6 stroke-width=11 stroke-linecap=round stroke-linejoin=round /></svg></div></div>
 <div id=s3><div id=dots style="position:absolute;left:40px;top:110px;background:#F1EBD9;border-radius:34px 34px 34px 8px;padding:38px 40px;display:flex;gap:18px"><i></i><i></i><i></i></div><div class="b a" style="top:110px;font-size:62px;font-weight:700">1. What do you need?</div><div class="b a" style="top:340px;font-size:62px;font-weight:700">2. By when?</div><div class="b a" style="top:570px;font-size:62px;font-weight:700">3. Formal or friendly?</div></div>
 <div id=s4><div class="b u" style="top:50px;width:620px">Friday off. I need a yes by Wednesday. Friendly.</div><div class="b a" style="top:275px;width:790px;font-size:47px;line-height:1.25">Hi Sam,<br><br>Could I take <b>this Friday off</b>? If you can let me know <b>by Wednesday</b>, I'll plan my week around it.<br><br>Thanks!</div></div>
</div>
<div id=end><div class=q>Before you answer, ask me 3 questions.</div><div class=n><canvas id=lg width=150 height=150></canvas>ToolSnack</div></div>
<script>
const D=__D__,C=D.cues,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),bk=x=>{x=cl(x);const c=1.5;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
{const x=$('#lg').getContext('2d'),P=[[0,0],[0,84],[20,66],[34,98],[51,90],[37,60],[64,60]],s=1.3;x.translate(20,10);x.scale(s,s);x.lineJoin='round';x.lineWidth=10;x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fillStyle=x.strokeStyle='#181829';x.fill();x.stroke();const d=(c,a)=>{x.fillStyle=c;a.forEach(([u,v,r])=>{x.beginPath();x.arc(u,v,r,0,7);x.fill()})};d('#FFC93C',[[49,25,13],[60,40,12],[40,14,9]]);d('#FF5C38',[[62,18,4.2],[74,30,3],[55,5,2.8]])}
const LINE='Before you answer, ask me 3 questions.';
const pop=(e,t,t0,d=.3)=>{const k=bk((t-t0)/d);e.style.opacity=t>=t0?1:0;e.style.transform=`scale(${.7+.3*k})`};
let last=-1;
function render(t){
 let i=0;C.forEach((c,j)=>{if(t>=c.a-.12)i=j});const c=C[i],w=c.x.split(' ');
 const split=i==5&&t>c.a+(c.b-c.a)*.30;$$('#cap span').length;const key=i+(split?.5:0);
 if(key!=last){$('#cap').innerHTML=w.map(x=>`<span>${x}</span>`).join('');last=key;if(i==5)[...$('#cap').children].forEach((e,j)=>e.style.display=(j<4)==split?'none':'inline-block')}
 const tot=w.reduce((s,x)=>s+x.length+2,0);let acc=0;[...$('#cap').children].forEach((e,j)=>{const ts=c.a+(c.b-c.a)*acc/tot-.06;acc+=w[j].length+2;e.style.opacity=(i==0&&j<4)?1:.22+.78*cl((t-ts)/.08)});
 const s=c.s;
 $('#win').style.display=s==5?'none':'';$('#end').style.display=s==5?'':'none';
 $('#s1').style.display=s<=1?'':'none';$('#s2').style.display=s==2?'':'none';$('#s3').style.display=s==3?'':'none';$('#s4').style.display=s==4?'':'none';
 if(s<=1){const t0=1.35,k=cl((t-t0)/.16),sh=t>t0+.16?Math.exp(-(t-t0-.16)*14)*14*Math.sin(t*90):0;
  const off=t>C[1].a?1-eo((t-C[1].a)/.2):1;const st=$('#stamp');st.style.opacity=k>0?off:0;st.style.transform=`rotate(-9deg) scale(${2.2-1.2*k*k})`;$('#win').style.transform=`translateX(${sh}px)`;
  $$('.mk').forEach((m,j)=>{const tt=C[2].a+[0,.5,.95][j];m.style.backgroundSize=`${100*eo((t-tt)/.35)}% 9px`})}
 else $('#win').style.transform='';
 if(s==2){const a=C[4].a,b=C[4].b-.1,n=Math.floor(LINE.length*cl((t-a)/(b-a)));$('#ln').textContent=LINE.slice(0,n);$('#ln').style.padding=n?'':'0';$('#car').style.opacity=(t*2%1<.55)?1:0;const q=(t-C[4].b-.12)/.22;$('#send').style.transform=`scale(${1-.18*Math.sin(Math.PI*cl(q))})`}
 if(s==3){const a=C[5].a,L=C[5].b-a;$('#dots').style.opacity=t<a+L*.36?1:0;$$('#dots i').forEach((e,j)=>e.style.transform=`translateY(${-12*Math.max(0,Math.sin(t*9-j*.9))}px)`);$$('#s3 .b').forEach((e,j)=>pop(e,t,a+L*[.36,.60,.76][j]))}
 if(s==4){const e=$$('#s4 .b');pop(e[0],t,C[6].a+.1);pop(e[1],t,C[7].a+.1)}
 if(s==5){const k=bk((t-C[8].a+.12)/.35);$('#end .q').style.transform=`scale(${.85+.15*k})`;$('#end .n').style.opacity=eo((t-C[8].a-.9)/.3)}
}
render(0)</script>'''
open('p.html','w').write(html.replace('__D__',json.dumps(D)))
