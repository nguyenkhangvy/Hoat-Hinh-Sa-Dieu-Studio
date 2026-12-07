"""Portable layered animation. Scene paths are relative to the JSON file."""
import argparse, json, math, subprocess, wave, struct
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageOps
import imageio_ffmpeg, timeline, re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs'
FF = imageio_ffmpeg.get_ffmpeg_exe()

def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf8')

def inventory():
    root = ROOT / 'kho-tai-nguyen'
    groups = {'image':'.png .webp .jpg .jpeg', 'audio':'.mp3 .wav .ogg .m4a',
              'source':'.fla .svg .psd', 'archive':'.zip .rar .7z', 'video':'.mp4 .mov'}
    rows = []
    for p in sorted(root.rglob('*')):
        if p.is_file() and p.name != '.gitkeep':
            kind = next((k for k,v in groups.items() if p.suffix.lower() in v.split()), 'other')
            words=set(re.findall(r'[^\W_]+',p.relative_to(root).as_posix().lower()))
            tags=sorted(words.intersection('vui buồn giận khóc cười sợ nam nữ già trẻ'.split()))
            rows.append(dict(suggested_tags=tags,path=p.relative_to(root).as_posix(), kind=kind, folder=p.parent.name))
    save(OUT/'inventory.json', rows)
    print(len(rows), 'assets')

def position(keys,t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for a,b in zip(keys,keys[1:]):
        if t <= b[0]:
            u=(t-a[0])/(b[0]-a[0])
            return [x+(y-x)*u for x,y in zip(a[1:],b[1:])]
    return keys[-1][1:]

@lru_cache(96)
def sprite(path,flip):
    with Image.open(path) as src:
        im=src.convert('RGBA')
    return ImageOps.mirror(im) if flip else im

def render(path,target=None,ensure_audio=False):
    scene=json.loads(path.read_text(encoding='utf-8-sig'))
    timeline.sync(scene,path.parent)
    w,h=scene.get('size',[1280,720])
    fps=scene.get('fps',24)
    duration=scene['seconds']
    tracks=scene.get('audio',[])
    output=target or OUT/(path.stem+'.mp4')
    tmp=output.with_suffix('.partial'+output.suffix)
    args=[FF,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-']
    filters=[]
    for i,tr in enumerate(tracks,1):
        args+=['-i',str(path.parent/tr['file'])]
        delay=round(1000*tr.get('start',0))
        filters.append(f"[{i}:a]adelay={delay}:all=1,volume={float(tr.get('gain',1))}[a{i}]")
    if ensure_audio and not tracks:
        args+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v','-map','1:a','-c:a','aac']
    if tracks:
        filters.append(''.join(f'[a{i+1}]' for i in range(len(tracks)))+f'amix=inputs={len(tracks)}:normalize=0,alimiter=latency=1,apad[m]')
        args+=['-filter_complex',';'.join(filters),'-map','0:v','-map','[m]','-c:a','aac','-ar','48000','-ac','2']
    if ensure_audio:args[args.index('-c:a')+1]='pcm_s16le'
    args+=['-t',str(duration),'-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(tmp)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for frame in range(round(duration*fps)):
            t=frame/fps
            canvas=Image.new('RGBA',(w,h),scene.get('background','#fff'))
            for layer in scene['layers']:
                if not layer.get('start',0)<=t<layer.get('end',duration):
                    continue
                speaking=any(a<=t<b for a,b in layer.get('beats',[]))
                file=layer['talk'] if speaking else layer['file']
                im=sprite(path.parent/file,layer.get('flip',False))
                x,y=position(layer.get('keys',[[0,0,0]]),t)
                canvas.alpha_composite(im,(round(x),round(y)))
            x,y,z=position(scene.get('camera',[[0,0,0,1]]),t)
            if z!=1 or x or y:
                if z<1 or min(x,y)<0 or x+w/z>w+.001 or y+h/z>h+.001:
                    raise ValueError(f'Camera outside canvas at {t}')
                canvas=canvas.resize((w,h),Image.Resampling.BICUBIC,box=(x,y,x+w/z,y+h/z))
            if frame in (0,round(duration*fps)//2,round(duration*fps)-1):
                canvas.save(output.parent/f'{output.stem}-{frame}.png')
            proc.stdin.write(canvas.convert('RGB').tobytes())
    if proc.returncode:
        raise RuntimeError('FFmpeg failed')
    tmp.replace(output)
    print(ascii(str(output)))

def demo():
    # Original geometric mascot. The transparent gap below the rail must show the coat.
    folder=OUT/'sample'
    folder.mkdir(exist_ok=True)
    ink='#243449'
    def tile(name,draw):
        im=Image.new('RGBA',(640,360))
        draw(ImageDraw.Draw(im))
        im.save(folder/name)
    def room(d):
        d.rectangle((0,0,640,360),'#eee1c8')
        d.rectangle((0,287,640,360),'#bd9270')
        d.rounded_rectangle((34,25,205,215),12,'#9bd1d4',ink,4)
        d.ellipse((65,49,110,94),'#ffda78')
        d.polygon([(37,174),(98,109),(140,153),(201,100),(201,211),(37,211)],'#639688')
        d.rounded_rectangle((224,152,362,285),14,'#915d46',ink,4)
        for x in (232,344):d.rectangle((x,280,x+12,326),ink)
    def bear(d,talk):
        d.rounded_rectangle((258,234,409,275),16,ink)
        d.rounded_rectangle((364,249,411,326),10,ink)
        d.rounded_rectangle((264,144,363,261),24,'#dd7753',ink,4)
        for x in (262,368):d.ellipse((x-22,44,x+22,88),ink)
        d.rounded_rectangle((246,55,388,171),54,'#fff8e6',ink,4)
        for x in (301,355):d.ellipse((x,104,x+10,118),ink)
        if talk:d.polygon([(314,134),(351,131),(337,146),(324,144)],ink)
        else:d.arc((315,123,348,138),5,175,ink,3)
    def rail(d):
        d.rectangle((335,216,348,281),'#915d46',ink,3)
        d.rounded_rectangle((222,211,354,225),6,'#b77a51',ink,3)
    def arm(d):
        d.line([(280,176),(270,199),(321,202)],ink,27)
        d.line([(280,176),(270,199),(321,202)],'#dd7753',20)
        d.rounded_rectangle((311,192,343,215),10,'#fff8e6',ink,3)
    tile('room.png',room)
    tile('rest.png',lambda d:bear(d,False))
    tile('talk.png',lambda d:bear(d,True))
    tile('rail.png',rail)
    tile('arm.png',arm)
    beats=[[.6,.82],[.93,1.18],[1.55,1.84],[2,2.28]]
    with wave.open(str(folder/'cue.wav'),'wb') as f:
        f.setparams((1,2,24000,0,'NONE',''))
        samples=bytearray(4*24000*2)
        for j,(a,b) in enumerate(beats):
            for i in range(round(a*24000),round(b*24000)):
                t=i/24000
                v=4800*min(1,(t-a)*50,(b-t)*25)*math.sin(2*math.pi*[330,392,494,392][j]*t)
                struct.pack_into('<h',samples,2*i,round(v))
        f.writeframes(samples)
    path=folder/'demo.json'
    save(path,dict(size=[640,360],seconds=4,camera=[[0,0,0,1],[4,84,30,1.24]],
        layers=[dict(file='room.png'),dict(file='rest.png',talk='talk.png',beats=beats),dict(file='rail.png'),dict(file='arm.png')],
        audio=[dict(file='cue.wav')]))
    render(path)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['demo','inventory','render','film'])
    parser.add_argument('scene',nargs='?',type=Path)
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.action in ('render','film'):
        if not args.scene:parser.error('Missing scene JSON')
        if args.action=='film':
            timeline.film(args.scene.resolve(),render,OUT)
        else:
            render(args.scene.resolve())
    elif args.action=='inventory':inventory()
    else:demo()
