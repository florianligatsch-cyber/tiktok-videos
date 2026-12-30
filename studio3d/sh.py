import glob,sys
from PIL import Image,ImageDraw
f=sorted(glob.glob('st/*.jpg'));n=int(sys.argv[1]) if len(sys.argv)>1 else 7;w=1960//n;h=w*16//9
for k in range(0,len(f),n*2):
    g=f[k:k+n*2];im=Image.new('RGB',(n*w,h*(2 if len(g)>n else 1)))
    for i,p in enumerate(g):
        a=Image.open(p).resize((w,h));ImageDraw.Draw(a).text((4,4),p[-9:-4],fill='red');im.paste(a,((i%n)*w,i//n*h))
    im.save(f's{k//(n*2)}.jpg',quality=88)
