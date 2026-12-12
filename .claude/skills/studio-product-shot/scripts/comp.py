import cv2,numpy as np
X0,Y0,SIDE=-390,-820,3000
bg=cv2.imread('bg.png'); bg=cv2.resize(bg,(SIDE,SIDE),interpolation=cv2.INTER_CUBIC)
cut=cv2.imread('cutraw.png',-1); C=cut[:,:,:3]; M=cut[:,:,3]
# warm, directional grade to match the window on the left
h,w=M.shape
ramp=np.linspace(1.04,0.94,w,dtype=np.float32)
gain=cv2.merge([np.tile(ramp*k,(h,1)) for k in (0.94,0.98,1.02)])
C=cv2.multiply(C,gain,dtype=cv2.CV_8U)
F=np.zeros((SIDE,SIDE,3),np.uint8); A=np.zeros((SIDE,SIDE),np.uint8)
x,y=-200-X0,-110-Y0
F[y:y+h,x:x+w]=C; A[y:y+h,x:x+w]=M
low=A.copy(); low[:y+110+1150]=0
for dx,dy,sig,op in [(8,12,11,0.42),(35,40,50,0.28)]:
    q=cv2.warpAffine(low,np.float32([[1,0,dx],[0,1,dy]]),(SIDE,SIDE))
    q=cv2.GaussianBlur(cv2.resize(q,(SIDE//4,SIDE//4)),(0,0),sig/4); q=cv2.resize(q,(SIDE,SIDE))
    bg=cv2.multiply(bg,cv2.merge([cv2.convertScaleAbs(q,alpha=-op,beta=255)]*3),scale=1/255)
a=cv2.merge([A]*3)
out=cv2.add(cv2.multiply(F,a,scale=1/255),cv2.multiply(bg,255-a,scale=1/255))
R=cv2.getRotationMatrix2D((SIDE/2,SIDE/2),-1.2,1.035)
out=cv2.warpAffine(out,R,(SIDE,SIDE),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite('LOQ-lifestyle.jpg',cv2.resize(out,(2000,2000),interpolation=cv2.INTER_AREA),[1,95])
