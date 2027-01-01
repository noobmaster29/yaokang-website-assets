import cv2,numpy as np,sys
for n in '140252 728924 181468 100124 024604 031516 917916 877724 331356 592540'.split():
    im=cv2.imread(f'v/a/p_{n}.jpg');h,w=im.shape[:2]
    g=cv2.GaussianBlur(im,(3,3),0)
    m=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
    d=(255-g.min(2)).astype(int)
    fg=(d>9).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    nn,l,st,_=cv2.connectedComponentsWithStats(fg);k=1+np.argmax(st[1:,4]);fg=(l==k).astype(np.uint8)
    cs,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fg=cv2.drawContours(np.zeros_like(fg),cs,-1,1,-1)
    if n not in('917916','592540'):
        cs,_=cv2.findContours(cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((41,41),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fg=cv2.drawContours(np.zeros_like(fg),[cv2.convexHull(max(cs,key=cv2.contourArea))],-1,1,-1)
    # open to drop floor shadow whiskers
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((41,41),np.uint8))
    er=cv2.erode(fg,np.ones((5,5),np.uint8))
    a=cv2.GaussianBlur(er.astype(np.float32),(0,0),1.3)
    ys,xs=np.where(er>0);p=8;b=(max(ys.min()-p,0),ys.max()+p,max(xs.min()-p,0),xs.max()+p)
    out=np.dstack([im,(a*255).astype(np.uint8)])[b[0]:b[1],b[2]:b[3]]
    cv2.imwrite(f'v/a/k_{n}.png',out);print(n,out.shape)
