import json, subprocess, os
S = json.load(open('shots/shots.json'))
FPS = 30
os.makedirs('seg', exist_ok=True)
lst = []
for i, s in enumerate(S):
    f0 = round(s['t'] * FPS); f1 = round((s['t'] + s['dur']) * FPS)
    n = f1 - f0; dur = n / FPS
    out = f'seg/{i:03d}.mp4'
    if s.get('clip'):
        x, y, w, h = s['_rect']
        src = '/home/claude/kit01/handoff/media/' + s['clip']
        clen = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
        k = dur / clen  # stretch/squeeze to fit narration
        fc = (f"[1:v]setpts={k:.5f}*(PTS-STARTPTS),fps={FPS},scale={w}:{h},tpad=stop_mode=clone:stop_duration=5[v];"
              f"[0:v][v]overlay={x}:{y}:shortest=0,format=yuv420p[o]")
        cmd = ['ffmpeg','-y','-loglevel','error','-loop','1','-framerate',str(FPS),'-i',s['png'],'-an','-i',src,
               '-filter_complex',fc,'-map','[o]','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','20','-r',str(FPS),out]
    else:
        cmd = ['ffmpeg','-y','-loglevel','error','-loop','1','-framerate',str(FPS),'-i',s['png'],'-frames:v',str(n),
               '-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-tune','stillimage','-r',str(FPS),out]
    subprocess.run(cmd, check=True)
    lst.append(f"file '{os.path.abspath(out)}'")
open('seg/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','seg/list.txt','-c','copy',
                'CI0209_TK01_BWM_picture_pennys_expedition.mp4'], check=True)
print('done')
