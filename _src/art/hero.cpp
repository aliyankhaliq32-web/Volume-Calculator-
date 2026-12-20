// Path tracer for the homepage hero: shapes on a two-layer stand, transparent background
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
#include <atomic>
#include <algorithm>
using F=float;
struct V{F x,y,z;};
static V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}static V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};}static V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static F len(V a){return sqrtf(dot(a,a));}static V nrm(V a){return a*(1/len(a));}
static V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static F smax(F a,F b,F k){F h=std::max(k-fabsf(a-b),0.f)/k;return std::max(a,b)+h*h*k*.25f;}
static V rotY(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x-s*p.z,p.y,s*p.x+c*p.z};}
static F rcyl(V p,F r,F h,F b){F dx=sqrtf(p.x*p.x+p.z*p.z)-r+b,dy=fabsf(p.y)-h+b;F ax=std::max(dx,0.f),ay=std::max(dy,0.f);return std::min(std::max(dx,dy),0.f)+sqrtf(ax*ax+ay*ay)-b;}
static F rbox(V p,V h,F b){F x=fabsf(p.x)-h.x+b,y=fabsf(p.y)-h.y+b,z=fabsf(p.z)-h.z+b;F ax=std::max(x,0.f),ay=std::max(y,0.f),az=std::max(z,0.f);return sqrtf(ax*ax+ay*ay+az*az)+std::min(std::max(x,std::max(y,z)),0.f)-b;}
static const F CA=-0.40f,PA=0.70f,CS=1.02f;
static F scene(V p,int&m){
  F d=1e9,t; m=0;
  t=rcyl(p-V{0,-.24f,0},3.28f,.24f,.05f); if(t<d){d=t;m=1;}
  t=rcyl(p-V{0,-.76f,0},3.36f,.25f,.05f); if(t<d){d=t;m=1;}
  t=rbox(rotY(p-V{-1.55f,CS,.62f},CA),{CS,CS,CS},.045f); if(t<d){d=t;m=2;}
  t=rcyl(p-V{.36f,2.2f,-1.2f},1.04f,2.2f,.05f); if(t<d){d=t;m=1;}
  {V q=p-V{.50f,0,1.38f};const F H=2.75f,R=1.17f;F L=sqrtf(H*H+R*R);F rho=sqrtf(q.x*q.x+q.z*q.z);t=smax((rho*H+(q.y-H)*R)/L,-q.y,.07f);if(t<d){d=t;m=2;}}
  {V q=rotY(p-V{1.98f,0,.36f},PA);const F H=2.4f,R=.86f;F L=sqrtf(H*H+R*R);F a=(fabsf(q.x)*H+(q.y-H)*R)/L,b=(fabsf(q.z)*H+(q.y-H)*R)/L;t=smax(smax(a,b,.07f),-q.y,.06f);if(t<d){d=t;m=1;}}
  return d;}
static V normal(V p){int m;const F e=.0015f;F a=scene(p+V{e,-e,-e},m),b=scene(p+V{-e,-e,e},m),c=scene(p+V{-e,e,-e},m),d=scene(p+V{e,e,e},m);return nrm(V{a-b-c+d,-a-b+c+d,-a+b-c+d});}
static bool march(V o,V d,F&t,int&m,F tmax){for(int i=0;i<220&&t<tmax;i++){F s=scene(o+d*t,m);if(s<.0007f)return true;t+=s*.96f;}return false;}
struct Rng{unsigned s;F f(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*(1.f/16777216.f);}};
static V env(V d){F u=d.y*.5f+.5f;F k=.34f+.34f*u;F side=std::max(0.f,dot(d,nrm(V{-.6f,.35f,.7f})));k+=.34f*side*side;return V{1.f,.975f,.945f}*k;}
static V KEY=nrm(V{-.85f,.92f,.58f});
static V cosdir(V n,Rng&r){F u=r.f(),a=6.2831853f*r.f(),s=sqrtf(u);V h=fabsf(n.x)>.6f?V{0,1,0}:V{1,0,0};V t=nrm(cross(h,n)),b=cross(n,t);return nrm(t*(s*cosf(a))+b*(s*sinf(a))+n*sqrtf(std::max(0.f,1-u)));}
static V radiance(V o,V d,Rng&r,F&alpha){V thr{1,1,1},L{0,0,0};
  for(int b=0;b<4;b++){F t=b?.004f:14.f;int m;if(!march(o,d,t,m,b?14.f:40.f)){if(!b){alpha=0;return{0,0,0};}L=L+thr*env(d);break;}
    if(!b)alpha=1;V p=o+d*t,n=normal(p);if(dot(n,d)>0)n=n*-1;
    V alb=m==2?V{.89f,.205f,.012f}:V{.93f,.775f,.655f};
    // soft sheen so the orange reads as smooth clay
    F fr=powf(1-std::max(0.f,-dot(n,d)),5.f)*.5f+.035f;
    V q=p+n*.003f;
    V k=nrm(KEY+V{r.f()-.5f,r.f()-.5f,r.f()-.5f}*.42f);F nl=dot(n,k);
    if(nl>0){F ts=.004f;int mm;if(!march(q,k,ts,mm,12.f)){V h=nrm(k-d);F sp=powf(std::max(0.f,dot(n,h)),38.f)*.16f;V c{1.f,.955f,.89f};L=L+thr*alb*c*(nl*.74f);if(!b)L=L+thr*c*(sp*nl);}}
    if(!b&&r.f()<fr){V rf=nrm(d-n*(2*dot(n,d))+V{r.f()-.5f,r.f()-.5f,r.f()-.5f}*.5f);if(dot(rf,n)>0){o=q;d=rf;continue;}}
    thr=thr*alb;o=q;d=cosdir(n,r);}
  return L;}
int main(int c,char**v){int W=atoi(v[1]),H=atoi(v[2]),S=atoi(v[3]);std::vector<F> buf(W*H*4);
  const F el=.265f,D=26.f;V ta{0,1.30f,0};V ro=ta+V{0,sinf(el)*D,cosf(el)*D};V fw=nrm(ta-ro),rt=nrm(cross(fw,V{0,1,0})),up=cross(rt,fw);
  F z=atof(v[5]),cy=atof(v[6]);std::atomic<int> row{0};auto work=[&]{for(int y;(y=row++)<H;)for(int x=0;x<W;x++){Rng r{(unsigned)(y*7919+x*104729+1)*2654435761u|1u};for(int i=0;i<8;i++)r.f();V a{0,0,0};F al=0;
    for(int s=0;s<S;s++){F px=x+(s%8+r.f())/8,py=y+(s/8%8+r.f())/8;F u=(px-W*.5f)/H*z,w=-(py-H*.5f)/H*z+cy;F A=0;V d=nrm(fw+rt*u+up*w);V q=radiance(ro,d,r,A);q.x=std::min(q.x,3.f);q.y=std::min(q.y,3.f);q.z=std::min(q.z,3.f);a=a+q*A;al+=A;}
    F*o=&buf[(y*W+x)*4];F k=al>0?1/al:0;o[0]=a.x*k;o[1]=a.y*k;o[2]=a.z*k;o[3]=al/S;}};
  std::vector<std::thread> T;for(unsigned i=0;i<std::thread::hardware_concurrency()-1;i++)T.emplace_back(work);for(auto&t:T)t.join();
  FILE*f=fopen(v[4],"wb");fprintf(f,"P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n",W,H);
  for(int i=0;i<W*H;i++){unsigned char b[4];for(int k=0;k<3;k++){F l=buf[i*4+k];l=l<.8f?l:.8f+.2f*(1-expf(-(l-.8f)/.2f));F s=l<=.0031308f?12.92f*l:1.055f*powf(l,1/2.4f)-.055f;b[k]=(unsigned char)(std::min(1.f,std::max(0.f,s))*255+.5f);}b[3]=(unsigned char)(buf[i*4+3]*255+.5f);fwrite(b,1,4,f);}fclose(f);
  // where world points land, so the arrows can be drawn crisply on top
  auto pr=[&](V p){V e=p-ro;F k=dot(e,fw);printf("%.4f %.4f\n",.5f*W/H+dot(e,rt)/k/z,.5f-(dot(e,up)/k-cy)/z);};
  V base{-1.55f,0,.62f};for(int i=0;i<8;i++){V l{(i&1?CS:-CS),(i&2?2*CS:0.f),(i&4?CS:-CS)};V w=rotY(l,-CA);pr(w+base);}
  V a0=ta;pr(a0);}
