"""Verify final video streams, decoding and companion accessibility files."""
import json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
folder=ROOT/'assets/videos'
manifest=json.loads((folder/'manifest.json').read_text())
assert len(manifest)==12
for item in manifest:
 slug=item['slug'];video=folder/(slug+'.mp4')
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
 types={s['codec_type'] for s in probe['streams']}
 assert {'audio','video'}<=types,slug
 duration=float(probe['format']['duration']);assert 15<duration<120,(slug,duration)
 stream=next(s for s in probe['streams'] if s['codec_type']=='video')
 assert (stream['width'],stream['height'])==(1280,720)
 assert (folder/(slug+'.vtt')).read_text().startswith('WEBVTT\n')
 for suffix in ['-poster.jpg','-transcript.txt']:assert (folder/(slug+suffix)).stat().st_size>100
 subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],stdout=subprocess.DEVNULL,check=True)
 print('PASS',slug,round(duration,1),'seconds: decodes, audio + video, captions, poster and transcript')
print('PASS: twelve complete video packages')
