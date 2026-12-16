from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,imageio_ffmpeg,re
R=Path('/home/user');W,H=1080,1920
BG='#f7f5f0'; BG2='#eeeadf'; CREAM='#12303a'; GOLD='#9a7a2e'; MUT='#4d6169'; RED='#9a5144'; PANEL='#eeeadf'; LINE='#d9d3c3'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(FB if b else F,n,layout_engine=ImageFont.Layout.RAQM)
def wrap(text,f,mw):
 out=[];line=''
 for word in text.split():
  cand=(line+' '+word).strip()
  if line and f.getlength(cand,direction='rtl',language='ar')>mw:out.append(line);line=word
  else:line=cand
 if line:out.append(line)
 return out
def draw_block(d,text,y,f,color,mw=900,spacing=22):
 for l in wrap(text,f,mw):d.text((W//2,y),l,font=f,fill=color,anchor='ma',direction='rtl',language='ar');y+=f.size+spacing
 return y
scenes=[
('اشتباه عاجل','قدم سخنة، حمرا ومتورمة؟','لو عندك اعتلال أعصاب—حتى من غير ألم—اشتبه في قدم شاركو.','ضعف الإحساس ممكن يخفي إصابات العضم.'),
('ما هي قدم شاركو؟','إصابة ممكن تتفاقم','كسور صغيرة قد تمر من غير ما تحس، والمشي يزود الضرر.','غياب الألم لا يستبعد شاركو.'),
('احمِ القدم فورًا','ثبّت وقلل التحميل','ابدأ سريعًا جهازًا مناسبًا يصل أسفل الركبة، مثل Air Walker Boot إذا اختاره المختص.','التصوير لا يؤخر حماية القدم.'),
('تنبيه مهم','الجهاز يحدده المختص','مش أي بوت جاهز من نفسك؛ بعض الأجهزة قابلة للإزالة.','لا توقف استخدام الجهاز إلا حسب خطة فريقك.'),
('مؤشر متابعة','فرق حرارة > ٢°م','قارن نفس الموضع في القدمين بقياس مناسب ومتكرر.','علامة للمتابعة، مش تشخيص لوحدها.'),
('اطلب المساعدة اليوم','جرح؟ صديد؟ حمى؟','احمرار بينتشر بسرعة أو تعب شديد؟ توجّه للطوارئ.','قلل المشي على القدم لحد ما تتفحص.')]
for i,(tag,title,desc,detail) in enumerate(scenes,1):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 d.ellipse((780,-200,1320,340),fill=BG2);d.ellipse((-240,1470,320,2030),fill=BG2)
 d.rectangle((0,0,W,18),fill=GOLD);d.line((74,105,W-74,105),fill=LINE,width=2)
 d.text((W-78,60),'د. محمود يونس',font=ft(37,True),fill=CREAM,anchor='ra',direction='rtl',language='ar')
 d.text((78,60),'توعية صحية',font=ft(27),fill=GOLD,anchor='la',direction='rtl',language='ar')
 d.rounded_rectangle((W//2-82,190,W//2+82,260),radius=32,fill=GOLD)
 d.text((W//2,225),f'{i:02d} / 06',font=ft(27,True),fill=BG2,anchor='mm')
 d.text((W//2,345),tag,font=ft(31,True),fill=GOLD,anchor='mm',direction='rtl',language='ar')
 y=draw_block(d,title,438,ft(62,True),CREAM,930,18)
 # footprint + thermometer line icon rendered as vectors
 cy=y+185;d.ellipse((W//2-105,cy-105,W//2+105,cy+105),outline=LINE,width=7)
 d.ellipse((W//2-20,cy-52,W//2+24,cy+4),fill=GOLD)
 for dx,dy,rr in [(-34,-60,11),(0,-78,12),(36,-76,11),(61,-54,10)]:d.ellipse((W//2+dx-rr,cy+dy-rr,W//2+dx+rr,cy+dy+rr),fill=GOLD)
 d.line((W//2-10,cy+20,W//2-26,cy+54),fill=GOLD,width=8)
 d.rounded_rectangle((70,cy+160,W-70,cy+500),radius=28,fill=PANEL,outline=LINE,width=2)
 yy=draw_block(d,desc,cy+222,ft(39,True),CREAM,835,20)+30
 draw_block(d,detail,yy,ft(30),MUT,835,17)
 d.line((75,H-185,W-75,H-185),fill=LINE,width=2)
 d.text((W//2,H-140),'التوعية لا تغني عن التقييم الطبي العاجل',font=ft(26),fill=MUT,anchor='mm',direction='rtl',language='ar')
 bx=78;by=H-70;bw=W-156;d.rounded_rectangle((bx,by,bx+bw,by+13),radius=6,fill=LINE);d.rounded_rectangle((bx,by,bx+int(bw*i/6),by+13),radius=6,fill=GOLD)
 im.save(R/f'charcot-reel-scene-{i:02d}.png',optimize=True)
Image.open(R/'charcot-reel-scene-01.png').save(R/'reel-charcot-foot-ar-poster.jpg',quality=93,optimize=True)
# Get audio duration
ff=imageio_ffmpeg.get_ffmpeg_exe();p=subprocess.run([ff,'-i',str(R/'charcot-foot-reel-voice.mp3')],capture_output=True,text=True)
m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',p.stderr)
if not m:raise SystemExit(p.stderr)
D=int(m.group(1))*3600+int(m.group(2))*60+float(m.group(3))
script=Path('charcot-foot-reel-script-ar.txt').read_text(encoding='utf-8').split('\n\n',1)[1].strip()
units=[]
for u in re.split(r'(?<=[؟.!])\s+',script.replace('\n',' ')):
 u=u.strip()
 if not u:continue
 if len(u)<=72:units.append(u)
 else:
  cur=''
  for part in re.split(r'(?<=[،؛])\s+',u):
   if cur and len(cur+' '+part)>72:units.append(cur);cur=part
   else:cur=(cur+' '+part).strip()
  if cur:units.append(cur)
weights=[max(18,len(u)) for u in units];gap=.18;weighted=D-gap*(len(units)-1);cursor=0

def stamp(t,ass=False):
 cs=round(t*(100 if ass else 1000));h=cs//(360000 if ass else 3600000);cs%=360000 if ass else 3600000;mi=cs//(6000 if ass else 60000);cs%=(6000 if ass else 60000);ss=cs//(100 if ass else 1000);sub=cs%(100 if ass else 1000);return f'{h}:{mi:02d}:{ss:02d}.{sub:02d}' if ass else f'{h:02d}:{mi:02d}:{ss:02d},{sub:03d}'
def asswrap(t,lim=40):
 words=t.split();ls=[];cur=''
 for w in words:
  q=(cur+' '+w).strip()
  if cur and len(q)>lim:ls.append(cur);cur=w
  else:cur=q
 if cur:ls.append(cur)
 return r'\N'.join(ls)
srt=[];ev=[]
for i,(u,w) in enumerate(zip(units,weights),1):
 dur=weighted*w/sum(weights);st=cursor;en=st+dur
 srt.append(f'{i}\n{stamp(st)} --> {stamp(en)}\n{u}\n')
 ev.append(f'Dialogue: 0,{stamp(st,True)},{stamp(en,True)},Default,,0,0,0,,{asswrap(u)}')
 cursor=en+gap
Path('reel-charcot-foot-ar.srt').write_text('\ufeff'+'\n'.join(srt),encoding='utf-8')
head='''[Script Info]
Title: Charcot Foot - Arabic Reel Captions
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,39,&H003A3012,&H002E7A9A,&H00F0F5F7,&HAADFEAEE,0,0,0,0,100,100,0,0,3,1,0,2,70,70,230,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
Path('reel-charcot-foot-ar.ass').write_text(head+'\n'.join(ev)+'\n',encoding='utf-8')
chweights=[175,145,185,105,165,145];durations=[D*x/sum(chweights) for x in chweights]
cmd=[ff,'-y']
for i,dur in enumerate(durations,1):cmd+=['-loop','1','-framerate','30','-t',f'{dur:.5f}','-i',str(R/f'charcot-reel-scene-{i:02d}.png')]
cmd+=['-i',str(R/'charcot-foot-reel-voice.mp3')]
chain=''.join(f'[{i}:v]' for i in range(6));filt=f"{chain}concat=n=6:v=1:a=0,setsar=1,subtitles='{R}/reel-charcot-foot-ar.ass'[v]"
cmd+=['-filter_complex',filt,'-map','[v]','-map','6:a:0','-t',f'{D:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(R/'reel-charcot-foot-ar.mp4')]
r=subprocess.run(cmd,capture_output=True,text=True)
if r.returncode:print(r.stderr[-5000:]);raise SystemExit(r.returncode)
print(f'duration={D:.1f}s scenes={len(scenes)} subtitle_cues={len(units)} bytes={(R/"reel-charcot-foot-ar.mp4").stat().st_size}')
