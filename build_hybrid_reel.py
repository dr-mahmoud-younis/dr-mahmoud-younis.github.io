from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import subprocess, imageio_ffmpeg, re
ROOT=Path('/home/user'); W,H=1080,1920
BG='#f7f5f0'; INK='#12303a'; MUT='#4d6169'; GOLD='#9a7a2e'; LINE='#d9d3c3'; PANEL='#eeeadf'; WHITE='#fffdf8'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FONT_B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False): return ImageFont.truetype(FONT_B if b else FONT,n,layout_engine=ImageFont.Layout.RAQM)
script=Path('hybrid-closed-loop-reel-script-ar.txt').read_text(encoding='utf-8').split('\n\n',1)[1].strip()
scenes=[
('ما هي؟','الحلقة المغلقة الهجين','حساس سكر مستمر + مضخة + خوارزمية','ثلاثة أجزاء تتبادل البيانات لتعديل الإنسولين.'),
('كيف تعمل؟','الإنسولين يتعدل تلقائيًا','الخوارزمية تتابع قراءة الحساس واتجاه السكر.','تزيد أو تقلل الإنسولين القاعدي؛ وبعض الأجهزة تصحح آليًا.'),
('لماذا «هجين»؟','ما زال لك دور','إدخال الوجبة أو جرعتها، متابعة النشاط، والاستجابة للتنبيهات.','التفاصيل تختلف بين جهاز وآخر.'),
('الفوائد والحدود','مساعدة ذكية، لا طيار آلي','قد تزيد الوقت في النطاق وتقلل بعض حالات الهبوط.','لكنها لا تمنع كل ارتفاع أو انخفاض ولا تستبدل التدريب.'),
('خطر تعطل التسريب','الإنذار قد لا يظهر','ارتفاع مستمر؟ افحص السكر والكيتونات حسب خطتك.','راجع الأنبوب، الخزان، مجموعة التسريب وموضع القنية.'),
('تنبيه عند التهيئة','افصل الأنبوب عن الجسم','اتبع تعليمات الجهاز عند تغيير الخزان أو مجموعة التسريب.','التهيئة والأنبوب متصل قد توصل إنسولين دون قصد.'),
('قبل أن تبدأ','تدريب + خطة احتياطية','تعلم التعامل مع الأعطال ومع من تتواصل.','الكيتونات أو القيء أو التنفس السريع تحتاج مساعدة عاجلة.')]
def wrap(text,f,maxw):
 words=text.split();out=[];cur=''
 for w in words:
  s=(cur+' '+w).strip()
  if cur and f.getlength(s,direction='rtl',language='ar')>maxw:out.append(cur);cur=w
  else:cur=s
 if cur:out.append(cur)
 return out
def centered(d,text,y,f,color,maxw=900,space=18):
 for line in wrap(text,f,maxw):
  d.text((W//2,y),line,font=f,fill=color,anchor='ma',direction='rtl',language='ar');y+=f.size+space
 return y
for i,(tag,title,summary,detail) in enumerate(scenes,1):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 d.rectangle((0,0,W,18),fill=GOLD);d.ellipse((860,-210,1240,170),fill=PANEL);d.ellipse((-190,1500,280,1950),fill=PANEL)
 d.line((72,106,W-72,106),fill=LINE,width=2)
 d.text((W-82,62),'د. محمود يونس',font=font(36,True),fill=INK,anchor='ra',direction='rtl',language='ar')
 d.text((82,62),'توعية صحية',font=font(26),fill=GOLD,anchor='la',direction='rtl',language='ar')
 d.rounded_rectangle((W//2-86,205,W//2+86,277),radius=35,fill=GOLD)
 d.text((W//2,241),f'{i:02d} / 07',font=font(28,True),fill=WHITE,anchor='mm')
 d.text((W//2,355),tag,font=font(30,True),fill=GOLD,anchor='mm',direction='rtl',language='ar')
 y=centered(d,title,455,font(65,True),INK,940,20)
 d.rounded_rectangle((W//2-55,y+35,W//2+55,y+44),radius=5,fill=GOLD)
 cy=y+165;d.ellipse((W//2-104,cy-104,W//2+104,cy+104),outline=LINE,width=6)
 # A sensor, pump and algorithm motif
 d.rounded_rectangle((W//2-66,cy-38,W//2-19,cy+38),radius=12,outline=GOLD,width=8)
 d.ellipse((W//2-52,cy-24,W//2-33,cy-5),fill=GOLD)
 d.rounded_rectangle((W//2+19,cy-50,W//2+67,cy+50),radius=10,outline=GOLD,width=8)
 d.line((W//2-14,cy,W//2+12,cy),fill=GOLD,width=8)
 d.polygon([(W//2+12,cy),(W//2+1,cy-10),(W//2+1,cy+10)],fill=GOLD)
 d.rounded_rectangle((78,cy+175,W-78,cy+510),radius=28,fill=PANEL,outline=LINE,width=2)
 yy=centered(d,summary,cy+232,font(37,True),INK,820,18)+25
 centered(d,detail,yy,font(29),MUT,820,15)
 d.line((78,H-190,W-78,H-190),fill=LINE,width=2)
 d.text((W//2,H-142),'المعلومات للتوعية • لا تغيّر علاجك دون طبيبك',font=font(26),fill=MUT,anchor='mm',direction='rtl',language='ar')
 bx=78;by=H-70;bw=W-156;d.rounded_rectangle((bx,by,bx+bw,by+13),radius=6,fill=LINE);d.rounded_rectangle((bx,by,bx+int(bw*i/7),by+13),radius=6,fill=GOLD)
 im.save(ROOT/f'hybrid-reel-scene-{i:02d}.png',optimize=True)
Image.open(ROOT/'hybrid-reel-scene-01.png').save(ROOT/'reel-hybrid-closed-loop-ar-poster.jpg',quality=92,optimize=True)
# Split narration into caption cues, with conservative character-weighted timing.
units=[]
for s in re.split(r'(?<=[؟.!])\s+',script.replace('\n',' ')):
 s=s.strip()
 if s:units.append(s)
short=[]
for u in units:
 if len(u)<=76:short.append(u);continue
 cur=''
 for part in re.split(r'(?<=[،؛])\s+',u):
  if cur and len(cur+' '+part)>76:short.append(cur);cur=part
  else:cur=(cur+' '+part).strip()
 if cur:short.append(cur)
units=short
ff=imageio_ffmpeg.get_ffmpeg_exe();r=subprocess.run([ff,'-i',str(ROOT/'hybrid-closed-loop-reel-voice.mp3')],capture_output=True,text=True)
m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',r.stderr)
if not m:raise SystemExit('audio duration unavailable')
D=int(m.group(1))*3600+int(m.group(2))*60+float(m.group(3));gap=.2;weighted=D-gap*(len(units)-1);weights=[max(18,len(x)) for x in units];sumw=sum(weights);cursor=0

def srtstamp(t):
 ms=round(t*1000);h=ms//3600000;ms%=3600000;mi=ms//60000;ms%=60000;ss=ms//1000;ms%=1000;return f'{h:02d}:{mi:02d}:{ss:02d},{ms:03d}'
def assstamp(t):
 cs=round(t*100);h=cs//360000;cs%=360000;mi=cs//6000;cs%=6000;ss=cs//100;cc=cs%100;return f'{h}:{mi:02d}:{ss:02d}.{cc:02d}'
def asswrap(t,lim=42):
 words=t.split();lines=[];cur=''
 for w in words:
  v=(cur+' '+w).strip()
  if cur and len(v)>lim:lines.append(cur);cur=w
  else:cur=v
 if cur:lines.append(cur)
 return r'\N'.join(lines)
srt=[];events=[]
for i,(u,w) in enumerate(zip(units,weights),1):
 dur=weighted*w/sumw;start=cursor;end=start+dur
 srt.append(f'{i}\n{srtstamp(start)} --> {srtstamp(end)}\n{u}\n')
 events.append(f'Dialogue: 0,{assstamp(start)},{assstamp(end)},Default,,0,0,0,,{asswrap(u)}')
 cursor=end+gap
(ROOT/'reel-hybrid-closed-loop-ar.srt').write_text('\ufeff'+'\n'.join(srt),encoding='utf-8')
header='''[Script Info]
Title: Hybrid Closed Loop - Arabic Reel Captions
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,38,&H00FFFFFF,&H0000FFFF,&H0012303A,&HAA12303A,0,0,0,0,100,100,0,0,3,1,0,2,76,76,235,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
(ROOT/'reel-hybrid-closed-loop-ar.ass').write_text(header+'\n'.join(events)+'\n',encoding='utf-8')
# Seven visual chapter slides, timed to match narration length.
chapter_weights=[160,155,190,180,235,210,180];durations=[D*x/sum(chapter_weights) for x in chapter_weights]
cmd=[ff,'-y']
for i,dur in enumerate(durations,1):cmd+=['-loop','1','-framerate','30','-t',f'{dur:.6f}','-i',str(ROOT/f'hybrid-reel-scene-{i:02d}.png')]
cmd+=['-i',str(ROOT/'hybrid-closed-loop-reel-voice.mp3')]
ins=''.join(f'[{i}:v]' for i in range(7));filt=f"{ins}concat=n=7:v=1:a=0,setsar=1,subtitles='{ROOT}/reel-hybrid-closed-loop-ar.ass'[v]"
cmd+=['-filter_complex',filt,'-map','[v]','-map','7:a:0','-t',f'{D:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(ROOT/'reel-hybrid-closed-loop-ar.mp4')]
r=subprocess.run(cmd,capture_output=True,text=True)
if r.returncode:print(r.stderr[-5000:]);raise SystemExit(r.returncode)
print('duration',D,'bytes',(ROOT/'reel-hybrid-closed-loop-ar.mp4').stat().st_size,'captions',len(units))
