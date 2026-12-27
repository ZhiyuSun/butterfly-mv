// press.c - turns a 3-channel ink-density picture into a printed sheet.
// in : BGRA cairo buffer; R=ink0 density, G=ink1, B=ink2 (0..255)
// out: RGB24
#ifndef DOT_GAIN
#define DOT_GAIN 0.029f   // steepness of the halftone dot edge
#endif
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
static int W=0,H=0;
static uint8_t *thr[3]; static uint8_t *grain,*mott; static uint8_t *fib;
static uint32_t s=2463534242u; static inline uint32_t rn(){s^=s<<13;s^=s>>17;s^=s<<5;return s;}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static void vnoise(uint8_t*o,int cell){ // value noise
  int gw=W/cell+3,gh=H/cell+3; float*g=malloc(sizeof(float)*gw*gh);
  for(int i=0;i<gw*gh;i++)g[i]=(rn()&65535)/65535.f;
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float fx=(float)x/cell,fy=(float)y/cell;int ix=fx,iy=fy;fx-=ix;fy-=iy;
    fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);
    float a=g[iy*gw+ix]*(1-fx)+g[iy*gw+ix+1]*fx,b=g[(iy+1)*gw+ix]*(1-fx)+g[(iy+1)*gw+ix+1]*fx;
    o[y*W+x]=(uint8_t)(255*(a*(1-fy)+b*fy));}
  free(g);}
void press_init(int w,int h,const float*pitch,const float*angle){
  W=w;H=h;int n=w*h;
  for(int k=0;k<3;k++){thr[k]=malloc(n);float a=angle[k]*M_PI/180,c=cosf(a),sn=sinf(a),f=2*M_PI/pitch[k];
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){float u=(x*c+y*sn)*f,v=(-x*sn+y*c)*f;
      float t=0.5f+0.25f*(cosf(u)+cosf(v)); // equalise so that coverage ~ density
      float e=t<.5f? 2*t*t : 1-2*(1-t)*(1-t); e=0.55f*t+0.45f*e;
      thr[k][y*w+x]=(uint8_t)(255*cl(0.05f+e*0.86f,0,1));}}
  grain=malloc(n);for(int i=0;i<n;i++)grain[i]=rn()>>24;
  uint8_t*g2=malloc(n);
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){int x1=x+1<w?x+1:x,y1=y+1<h?y+1:y;
    g2[y*w+x]=(grain[y*w+x]*2+grain[y*w+x1]+grain[y1*w+x]+grain[y1*w+x1]*0+0)/4;}
  free(grain);grain=g2;
  mott=malloc(n);uint8_t*m1=malloc(n),*m2=malloc(n);vnoise(m1,9);vnoise(m2,60);
  for(int i=0;i<n;i++)mott[i]=(m1[i]+m2[i])/2;
  fib=malloc(n);vnoise(fib,3);for(int i=0;i<n;i++)fib[i]=(fib[i]+m2[i]+grain[i])/3;
  free(m1);free(m2);}
// ink rgb 0..255, off: per-ink dx,dy ; seed shifts the grain
void press(const uint8_t*in,int stride,const float*ink,const int*off,const float*paper,int seed,float dirt,uint8_t*out){
  int gx=(seed*197)%W,gy=(seed*131)%H;
  float lut[3][3][256];
  for(int k=0;k<3;k++)for(int c=0;c<3;c++)for(int i=0;i<256;i++){float cov=i/255.f;lut[k][c][i]=1-cov*(1-ink[k*3+c]/255.f);}
  static const int ch[3]={2,1,0};
  for(int y=0;y<H;y++){int yy=(y+gy)%H;
    for(int x=0;x<W;x++){int xx=x+gx;if(xx>=W)xx-=W;int p=y*W+x,q=yy*W+xx;
      float pf=1-0.05f*(fib[q]/255.f-0.5f)*2*0.6f; float r=paper[0]*pf,g=paper[1]*pf,b=paper[2]*pf;
      for(int k=0;k<3;k++){int sx=x-off[k*2],sy=y-off[k*2+1];sx=sx<0?0:sx>=W?W-1:sx;sy=sy<0?0:sy>=H?H-1:sy;
        int d=in[sy*stride+sx*4+ch[k]]; if(d<3)continue;
        float dd=d+(grain[(q+k*7919)%(W*H)]-128)*0.16f*dirt;
        float cov=(dd-thr[k][p])*DOT_GAIN+0.5f; // soft dot edge
        cov=cl(cov,0,1); if(k){cov=cov*0.72f+0.28f*d/255.f;}
        // ink lay-down: uneven, small pinholes
        float lay=1-0.16f*dirt*(1-mott[(q+k*3571)%(W*H)]/255.f);
        int gr=grain[(q+k*104729)%(W*H)]; if(gr>214)lay-=0.0045f*(gr-214)*dirt*1.6f;
        int c=(int)(cov*lay*255);
        r*=lut[k][0][c];g*=lut[k][1][c];b*=lut[k][2][c];}
      out[p*3]=(uint8_t)cl(r,0,255);out[p*3+1]=(uint8_t)cl(g,0,255);out[p*3+2]=(uint8_t)cl(b,0,255);}}}
