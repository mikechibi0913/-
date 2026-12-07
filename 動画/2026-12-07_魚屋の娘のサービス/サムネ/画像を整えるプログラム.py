import numpy as np, cv2
im=cv2.imread('up4x.png'); H,W=im.shape[:2]
w=int(H*16/9); x0=(W-w)//2; im=im[:,x0:x0+w]
im=cv2.resize(im,(2560,1440),interpolation=cv2.INTER_AREA).astype(np.float32)/255
# local contrast (CLAHE on L)
lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); L=lab[...,0]
cl=cv2.createCLAHE(clipLimit=1.6,tileGridSize=(8,8)).apply((L*255/100).astype(np.uint8)).astype(np.float32)*100/255
lab[...,0]=L*0.55+cl*0.45; im=cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)
# vibrance
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); S=hsv[...,1]; hsv[...,1]=np.clip(S+(1-S)*S*0.45,0,1); im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
# warm, slight
im[...,2]*=1.03; im[...,0]*=0.975
# gloss: bloom on highlights
lum=im.mean(2); hi=np.clip((lum-0.72)/0.28,0,1)[...,None]*im
bl=cv2.GaussianBlur(hi,(0,0),12); im=1-(1-im)*(1-bl*0.35)
# gentle S-curve
im=np.clip(im,0,1); im=im+0.10*im*(1-im)*(2*im-1)*-1*-1
# sharpen
b=cv2.GaussianBlur(im,(0,0),2.0); im=np.clip(im+(im-b)*0.6,0,1)
# vignette
yy,xx=np.mgrid[0:1440,0:2560]; d=np.sqrt(((xx-1280)/1280)**2+((yy-700)/760)**2)
im*=(1-0.18*np.clip(d-0.55,0,1)**1.5)[...,None]
out=(np.clip(im,0,1)*255+.5).astype(np.uint8)
cv2.imwrite('改善版_2560.png',out)
cv2.imwrite('改善版_1920.jpg',cv2.resize(out,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,92])
# before/after crops
src=cv2.resize(cv2.imread('src.png'),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)[:,x0:x0+w]; src=cv2.resize(src,(2560,1440))
for n,(x,y,s) in {'face':(1500,180,700),'fish':(1700,850,700),'man':(250,250,700)}.items():
  cv2.imwrite(f'cmp_{n}.png',np.hstack([src[y:y+s,x:x+s],out[y:y+s,x:x+s]]))
