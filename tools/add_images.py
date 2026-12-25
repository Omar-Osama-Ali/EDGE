#!/usr/bin/env python3
"""python3 tools/add_images.py <product-slug> photo1.jpg photo2.jpg ...   (needs: pip install pillow)
Replaces that product's gallery and updates data/products.json."""
import sys,os,json
from PIL import Image,ImageOps
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=f'{R}/data/products.json'
slug,files=sys.argv[1],sys.argv[2:]
P=json.load(open(F,encoding='utf-8'));p=next((x for x in P if x['slug']==slug),None)
if not p or not files: sys.exit('Unknown slug or no photos. Add the product to data/products.json first.')
def save(im,w,h,out):
    c=Image.new('RGB',(w,h),im.getpixel((2,2)));f=ImageOps.contain(im,(w,h),Image.LANCZOS);c.paste(f,((w-f.width)//2,(h-f.height)//2));c.save(f'{R}/assets/img/{out}',quality=83)
p['images']=[]
for i,x in enumerate(files,1):
    im=ImageOps.exif_transpose(Image.open(x)).convert('RGB');n=f'{slug}-{i}'
    save(im,900,1125,n+'.webp');save(im,480,600,n+'-t.webp')
    if i==1: save(im,1000,1000,slug+'-og.jpg')
    p['images'].append(n)
json.dump(P,open(F,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print('Done. Now run build.py')
