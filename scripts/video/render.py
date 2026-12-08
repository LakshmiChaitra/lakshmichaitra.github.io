"""Create project overview MP4s, captions, posters and transcripts with local tools.
Requires Pillow, edge-tts in a Python environment, ffmpeg and ffprobe.
The scenes are explanations; diagrams are labelled as schematic, not recordings.
"""
from pathlib import Path
import json,subprocess,concurrent.futures,math,hashlib,os
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]
WORK=Path('/private/tmp/portfolio-video-build-neerja');WORK.mkdir(exist_ok=True)
OUT=ROOT/'assets/videos';OUT.mkdir(exist_ok=True)
DATA=json.loads((Path(__file__).parent/'storyboards.json').read_text())
VOICE='en-IN-NeerjaExpressiveNeural'
NEURAL_PYTHON=os.environ.get('PORTFOLIO_NEURAL_PYTHON','/private/tmp/portfolio-neural-voices/bin/python')
INK='#142d3c'; PAPER='#f5f3ec'; MUTED='#b8cbd0'; ACCENT='#c5d8c3'
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(n,bold=False):return ImageFont.truetype(BOLD if bold else FONT,n)
def run(a):return subprocess.run(a,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
def duration(p):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]).stdout)
def wrapped(d,t,f,width):
 lines=[];line=''
 for w in t.split():
  trial=(line+' '+w).strip()
  if d.textlength(trial,font=f)>width and line:lines.append(line);line=w
  else:line=trial
 if line:lines.append(line)
 return lines

def schematic(p,scene):
 im=Image.new('RGB',(566,302),'#e7ece7');d=ImageDraw.Draw(im);color='#193d3f';stroke='#a7b8b1'
 def txt(x,y,t,n=18,b=False):d.text((x,y),t,font=font(n,b),fill=color)
 def box(x,y,w,h,t,n=16):
  d.rounded_rectangle((x,y,x+w,y+h),radius=4,fill='#f5f3ec',outline=stroke,width=2)
  lines=wrapped(d,t,font(n),w-22)
  for j,line in enumerate(lines):txt(x+11,y+12+j*(n+5),line,n)
 def line(a,b):d.line((*a,*b),fill=stroke,width=3)
 k=p['visual'];txt(20,14,'SCHEMATIC / '+('PROPOSED' if k in ['graph','uncertainty'] else 'PROJECT CONCEPT'),11)
 if k=='quantum':
  vals=[0,0,1,0,0]
  for i,v in enumerate(vals):
   x=53+i*114
   if i<4:line((x,106),(x+114,106));line((x+57,106),(x+57,187));box(x+40,176,34,43,str(vals[i]^vals[i+1]),20)
   d.ellipse((x-26,80,x+26,132),fill=color if v else '#f5f3ec',outline=color,width=2);d.text((x-7,90),str(v),font=font(24),fill='#fff' if v else color)
  txt(23,257,'One bit flip → two changed parity checks',18)
 elif k=='language':
  for i,t in enumerate(['Hindi','Urdu','Punjabi','Pashto']):box(15+i*139,65,124,55,t,18);line((77+i*139,120),(77+i*139,157))
  line((77,157),(494,157));line((280,157),(280,185));box(108,185,350,65,'Spelling + context → token label',19);txt(91,265,'Shared vocabulary can remain ambiguous.',17)
 elif k=='graph':
  pts=[(70,95),(65,222),(260,157),(455,80),(490,190),(405,255)]
  for a,b in [(0,2),(1,2),(2,3),(2,4),(2,5)]:line(pts[a],pts[b])
  for i,(x,y) in enumerate(pts):d.ellipse((x-23,y-23,x+23,y+23),fill='#f5f3ec',outline=color,width=2);txt(x-7,y-11,chr(65+i),19)
 elif k=='castle':
  names=['Drowned Cathedral','Ashen Library','Winter Observatory','Moonlit Conservatory']
  for i,t in enumerate(names):
   x=24+(i%2)*278;y=65+(i//2)*104;box(x,y,240,73,t,20)
  line((264,101),(302,101));line((264,205),(302,205));line((143,138),(143,169));line((422,138),(422,169))
 elif k=='learner':
  if scene==2:
   txt(24,55,'HELD-OUT ACCURACY / 2014J',14,True)
   for y,label,val in [(108,'XGBoost',.680920),(187,'Majority',.592142)]:
    txt(24,y,label,18);d.rectangle((150,y,535,y+25),fill='#ccd8cd');d.rectangle((150,y,150+385*val,y+25),fill='#315e4f');txt(150,y+33,f'{val*100:.2f}%',17,True)
  else:
   box(28,80,235,110,'16,974 training records',24);box(302,80,235,110,'9,214 held-out records',24);txt(30,235,'Days 0–27 features · student overlap excluded',16)
 else:
  labels={'workspace':['Projects + tasks','Shared state','Local storage'],'boutique':['Collections','Responsive browsing','Enquiry links'],'academy':['Course details','Timetable + album','Registration preview'],'commerce':['Cart: sizes M + L','Fit + return-risk','Optional choice'],'uncertainty':['Predict baseline','Calibrate separately','Stress-test shifts'],'retrieval':['Read documents','Rank passages','Inspect sources'],'speech':['Audio upload','Whisper Tiny q8','Text + timed SRT']}[k]
  for i,t in enumerate(labels):
   x=19+i*183;box(x,95,164,90,t,20)
   if i<2:line((x+164,140),(x+183,140))
  note={'workspace':'Local workspace · no real-time collaboration','boutique':'Client frontend · no payment backend claimed','academy':'Static demo · service connections pending','commerce':'Customer choice + merchant visibility','uncertainty':'Research plan · no experimental results','retrieval':'Live browser: BM25, not generated answers','speech':'Pretrained model · on-device upload processing'}[k]
  txt(22,235,note,16)
 return im

def render_frame(p,n,path):
 scene=p['scenes'][n];im=Image.new('RGB',(1280,720),INK);d=ImageDraw.Draw(im)
 d.text((50,27),'P. LAKSHMI CHAITRA  /  PROJECT OVERVIEWS',font=font(13),fill=MUTED)
 d.text((1128,27),f'{n+1:02} / 04',font=font(13),fill=MUTED)
 d.line((50,59,1230,59),fill='#405963',width=1)
 d.text((50,82),p['name'],font=font(39,True),fill=PAPER)
 d.text((52,137),p['status'].upper(),font=font(12),fill=ACCENT)
 lines=wrapped(d,scene['title'],font(29,True),480)
 y=196
 for t in lines:d.text((50,y),t,font=font(29,True),fill=PAPER);y+=37
 y+=25
 for point in scene['points']:
  d.ellipse((53,y+9,59,y+15),fill=ACCENT)
  for j,t in enumerate(wrapped(d,point,font(21),445)):d.text((73,y+j*29),t,font=font(21),fill=MUTED)
  y+=len(wrapped(d,point,font(21),445))*29+18
 picture=None
 if n==0 and p.get('screen') and p['screen'].endswith(('.png','.jpg')):
  picture=Image.open(ROOT/'assets/project-previews'/p['screen']).convert('RGB');picture.thumbnail((566,302),Image.Resampling.LANCZOS)
  panel=Image.new('RGB',(566,302),'#e7ece7');panel.paste(picture,((566-picture.width)//2,(302-picture.height)//2));picture=panel
 else:picture=schematic(p,n)
 im.paste(picture,(664,193));d.text((666,511),'PROJECT SCREEN' if n==0 and p.get('screen','').endswith(('.png','.jpg')) else 'EXPLANATORY VISUAL · NOT EXPERIMENTAL DATA',font=font(11),fill=MUTED)
 d.rectangle((0,555,1280,720),fill='#10232f')
 # Burned-in captions make the downloaded MP4 understandable without sidecar files.
 lines=wrapped(d,scene['speech'],font(21),1160)
 assert len(lines)<=5,(p['slug'],n,len(lines))
 for j,line in enumerate(lines):d.text((60,576+j*26),line,font=font(21),fill=PAPER)
 d.rectangle((50,708,1230,711),fill='#405963');d.rectangle((50,708,50+1180*(n+1)/4,711),fill=ACCENT)
 im.save(path,optimize=True)

def stamp(t):
 ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}'

def build(p):
 work=WORK/p['slug'];work.mkdir(exist_ok=True)
 mp4=OUT/(p['slug']+'.mp4');vtt=['WEBVTT',''];offset=0;parts=[]
 for n,scene in enumerate(p['scenes']):
  wav=work/f'{n}.mp3';png=work/f'{n}.png';part=work/f'{n}.mp4';txt=work/f'{n}.txt';txt.write_text(scene['speech'])
  run([NEURAL_PYTHON,str(Path(__file__).parent/'neural_narration.py'),str(txt),str(wav),VOICE])
  dur=duration(wav)+.35;render_frame(p,n,png)
  run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate','15','-i',str(png),'-i',str(wav),'-t',str(dur),'-vf',f'fade=t=in:st=0:d=0.22,fade=t=out:st={dur-.18:.3f}:d=0.18,format=yuv420p','-af','apad','-c:v','libx264','-preset','veryfast','-crf','24','-threads','2','-c:a','aac','-b:a','64k','-ar','44100','-ac','1','-movflags','+faststart',str(part)])
  actual=duration(part);vtt.extend([str(n+1),f'{stamp(offset)} --> {stamp(offset+actual)}',scene['speech'],'']);offset+=actual;parts.append(part)
  if n==0:Image.open(png).save(OUT/(p['slug']+'-poster.jpg'),quality=88,optimize=True)
  print(p['slug'],f'scene {n+1}/4',flush=True)
 concat=work/'parts.txt';concat.write_text(''.join("file '"+str(p)+"'\n" for p in parts))
 run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(mp4)])
 (OUT/(p['slug']+'.vtt')).write_text('\n'.join(vtt))
 transcript='\n\n'.join(scene['title']+'\n'+scene['speech'] for scene in p['scenes'])
 (OUT/(p['slug']+'-transcript.txt')).write_text(p['name']+' — project overview\n'+p['status']+'\nEnglish narration: synthetic Indian-English Neerja Expressive voice.\n\n'+transcript+'\n')
 result={'slug':p['slug'],'duration_seconds':round(duration(mp4),2),'bytes':mp4.stat().st_size,'sha256':hashlib.sha256(mp4.read_bytes()).hexdigest(),'narration':'Synthetic Indian-English narration','voice':VOICE,'voice_locale':'en-IN','caption_language':'en','type':'project overview'}
 print('COMPLETE',p['slug'],result['duration_seconds'],result['bytes'],flush=True);return result

if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(build,DATA))
 (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
 print('Built',len(results),'narrated, captioned videos;',sum(x['bytes'] for x in results),'bytes total.',flush=True)
