"""Speech timing and sequential scene export."""
from array import array
import json, subprocess, sys, tempfile
from pathlib import Path
import imageio_ffmpeg

FF=imageio_ffmpeg.get_ffmpeg_exe()

def speech(path, start=0):
    raw=subprocess.check_output([FF,'-v','error','-i',str(path),'-ac','1','-ar','8000','-f','s16le','-'])
    samples=array('h',raw)
    if sys.byteorder!='little':
        samples.byteswap()
    # 50 ms windows. Hold short closed frames inside sustained speech.
    levels=[sum(abs(v) for v in samples[i:i+400])/400 for i in range(0,len(samples),400)]
    threshold=max(35,max(levels,default=0)*.06)
    beats=[]
    run=0
    for i,level in enumerate(levels):
        run=run+1 if level>threshold else 0
        if run and (run-1)%5<3:
            t=start+i*.05
            if beats and abs(beats[-1][1]-t)<.001:
                beats[-1][1]=t+.05
            else:
                beats.append([t,t+.05])
    return beats

def sync(scene,folder):
    for layer in scene['layers']:
        if 'speaker' not in layer or 'beats' in layer:
            continue
        tracks=[a for a in scene.get('audio',[]) if a.get('speaker')==layer['speaker']]
        if not tracks or 'talk' not in layer:
            raise ValueError('Missing voice track or talk image for '+layer['speaker'])
        layer['beats']=[b for a in tracks for b in speech(folder/a['file'],a.get('start',0))]

def film(path,render,out):
    names=json.loads(path.read_text(encoding='utf-8-sig'))['scenes']
    if not names:
        raise ValueError('Empty scene list')
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        folder=Path(tmp)
        clips=[]
        size=None
        for i,name in enumerate(names):
            source=path.parent/name
            scene=json.loads(source.read_text(encoding='utf-8-sig'))
            spec=(scene.get('size',[1280,720]),scene.get('fps',24))
            if size and spec!=size:
                raise ValueError('Use matching size and fps in '+name)
            size=spec
            clip=folder/f'{i:04}.mov'
            render(source,clip,True)
            clips.extend(['file '+clip.name,'duration '+str(scene['seconds'])])
        (folder/'list.txt').write_text(chr(10).join(clips),encoding='ascii')
        target=out/(path.stem+'-film.mp4')
        subprocess.run([FF,'-v','error','-y','-f','concat','-i','list.txt','-c:v','copy','-c:a','aac','-movflags','+faststart','film.mp4'],cwd=folder,check=True)
        (folder/'film.mp4').replace(target)
        print(ascii(str(target)))
