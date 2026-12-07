import numpy as np, onnxruntime as ort
from PIL import Image
s=ort.InferenceSession('models/esrgan.onnx',providers=['CPUExecutionProvider'])
img=np.asarray(Image.open('thumb/src.png').convert('RGB')).astype(np.float32)/255.
H,W,_=img.shape; T=128; O=16; st=T-2*O
pad=np.pad(img,((O,O+T),(O,O+T),(0,0)),mode='reflect')
out=np.zeros((H*4,W*4,3),np.float32)
for y in range(0,H,st):
  for x in range(0,W,st):
    t=pad[y:y+T,x:x+T].transpose(2,0,1)[None]
    r=s.run(None,{'image':t})[0][0].transpose(1,2,0)
    c=r[O*4:(O+st)*4,O*4:(O+st)*4]
    hh=min(st,H-y)*4; ww=min(st,W-x)*4
    out[y*4:y*4+hh,x*4:x*4+ww]=c[:hh,:ww]
Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)).save('thumb/up4x.png')
print(out.shape, out.min(), out.max())
