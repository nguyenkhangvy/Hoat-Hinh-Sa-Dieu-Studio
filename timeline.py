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
    return voice_beats(samples, 8000, start)


def voice_beats(samples, rate, start=0):
    """Open on voice energy peaks, close at dips and pauses."""
    size = max(1, round(rate * .025))
    levels = [sum(abs(float(v)) for v in samples[i:i+size]) / size
              for i in range(0, len(samples), size)]
    floor = max(35, max(levels, default=0) * .035)
    peaks = []
    for i, level in enumerate(levels):
        if level <= floor or level < max(levels[max(0,i-2):i+3]):
            continue
        if peaks:
            prev = peaks[-1]
            valley = min(levels[prev:i+1])
            if i-prev < 4 or valley > .62 * min(level, levels[prev]):
                if level > levels[prev]:
                    peaks[-1] = i
                continue
        peaks.append(i)
    beats = []
    for j, peak in enumerate(peaks):
        left, right = peak, peak+1
        threshold = max(floor, levels[peak] * .27)
        while left > 0 and levels[left-1] > threshold:
            left -= 1
        while right < len(levels) and levels[right] > threshold:
            right += 1
        if j:
            left = max(left, (peaks[j-1]+peak)//2+1)
        if j+1 < len(peaks):
            right = min(right, (peak+peaks[j+1])//2-1)
        end = min(len(samples), max(peak+1,right)*size)
        beats.append([start+left*size/rate, start+end/rate])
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
