import sys,json,base64,subprocess,os
from playwright.sync_api import sync_playwright
k=sys.argv[1];mode=sys.argv[2];d=json.load(open(f'a/{k}.json'))
html='<canvas id=c width=1080 height=1920></canvas><script>'+open('lib.js').read()+'\n'+open(f's_{k}.js').read()+'</script>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.set_content(html);g.evaluate('v=>init(v)',d)
    if mode=='sheet':
        # one still per line, late in the line
        fr=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
        ls=d['lines'];ts=[(ls[i]['s']+(ls[i+1]['s'] if i+1<len(ls) else ls[i]['e']+.4)*2)/3 for i in (fr or range(len(ls)))]
        from PIL import Image;import io
        n=len(ts);co=8;w=270 if len(ts)>8 else 480
        if n<=8:co=4
        hh=w*16//9;im=Image.new('RGB',(co*w,((n+co-1)//co)*hh))
        for i,x in enumerate(ts):
            j=Image.open(io.BytesIO(base64.b64decode(g.evaluate('n=>frame(n,1)',int(x*30)))));im.paste(j.resize((w,hh)),((i%co)*w,(i//co)*hh))
        im.save(f'sh_{k}.jpg',quality=88)
    else:
        out=f'{k}_tmp.mp4'
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'a/{k}_mix.wav','-map','0:v','-map','1:a','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-colorspace','bt470bg','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(d['L']),out],stdin=subprocess.PIPE)
        for n in range(d['F']):f.stdin.write(base64.b64decode(g.evaluate('n=>frame(n,1)',n)))
        f.stdin.close()
        if f.wait()==0:os.rename(out,f'{k}.mp4');print(k,'done')
    b.close()
