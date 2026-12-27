"""The cover picture: the film frame at 3:11.9, drawn at twice the size into build/base_4k.png."""
import os,sys;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.join(ROOT,'src'))
import ctypes,numpy as np,cairocffi as C,cv2,kit
def surf2(w=1920,h=1080):
    s=C.ImageSurface(C.FORMAT_ARGB32,w*2,h*2);s.set_device_scale(2,2);c=C.Context(s)
    c.set_antialias(C.ANTIALIAS_BEST);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);return s,c
kit.surf=surf2      # before the scenes are imported: they take surf from kit
import act4
from kit2 import Sc,FPS
k0,k1=next(x[1:3] for x in act4.LIST if x[0]=='roofB');A,inks=act4.roofB_sc(Sc(int(191.9*FPS)/FPS,k0,k1))[:2]
A=np.ascontiguousarray(A);H,W=A.shape[:2];L=kit.load_press(.05);f=kit._f
L.press_init(W,H,f(kit._pitch*2),f(kit._ang))
ink=np.array([kit.INK[q] for q in inks],np.float32).ravel();out=np.empty((H,W,3),np.uint8);off=np.array([0,0,6,-4,-4,6],np.int32)
L.press(A.ctypes.data_as(ctypes.c_void_p),W*4,f(ink),off.ctypes.data_as(ctypes.c_void_p),f(np.array(kit.PAPER,np.float32)),7,ctypes.c_float(1.),out.ctypes.data_as(ctypes.c_void_p))
cv2.imwrite(os.path.join(ROOT,'build','base_4k.png'),out[:,:,::-1]);print('build/base_4k.png',W,H)
