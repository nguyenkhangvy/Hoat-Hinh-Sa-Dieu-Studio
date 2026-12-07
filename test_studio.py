import json, tempfile, subprocess
from pathlib import Path
import studio, timeline

# A sustained vowel stays open. Two uneven syllables close at the dip.
assert timeline.voice_beats([1000]*800, 1000) == [[0,.8]]
levels = [0,0,500,900,600,200,100,450,950,500,400,300,0,0]
samples = [level for level in levels for _ in range(25)]
beats = timeline.voice_beats(samples, 1000)
assert len(beats) == 2
assert beats[0][1] < beats[1][0] and beats[1][1] <= .3
assert timeline.voice_beats([0]*1000, 1000) == []

with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    studio.OUT=root
    studio.demo()
    folder=root/'sample'
    scene=json.loads((folder/'demo.json').read_text())
    actor=scene['layers'][1]
    del actor['beats']
    actor['speaker']=scene['audio'][0]['speaker']='Ba'
    timeline.sync(scene,folder)
    assert actor['beats'] and actor['beats'][0][0]>=.59
    assert not any(a<=1.4<b for a,b in actor['beats'])
    del actor['beats']
    studio.save(folder/'voice.json',scene)
    del actor['speaker']
    del scene['audio']
    studio.save(folder/'silent.json',scene)
    studio.save(folder/'episode.json',dict(scenes=['silent.json','voice.json']))
    timeline.film(folder/'episode.json',studio.render,root)
    movie=root/'episode-film.mp4'
    raw=subprocess.check_output([studio.FF,'-v','error','-i',str(movie),'-vf','scale=1:1','-pix_fmt','gray','-f','rawvideo','-'])
    assert len(raw)==192,len(raw)
    assert timeline.speech(movie)[0][0]>4.5
    print('OK')
