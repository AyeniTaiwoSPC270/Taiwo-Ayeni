import numpy as np,sys
from scipy.signal import butter,sosfilt,lfilter
SR=48000;rng=np.random.default_rng(7)
def T(d):return np.arange(int(d*SR))/SR
def filt(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def hz(m):return 440*2**((m-69)/12)
class Mix:
    def __init__(s,d):s.a=np.zeros((int((d+3)*SR),2));s.d=d
    def add(s,x,t,g=1,p=0):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        n=min(len(x),len(s.a)-i)
        if n>0:s.a[i:i+n,0]+=x[:n]*g*np.cos((p+1)*np.pi/4)*1.2;s.a[i:i+n,1]+=x[:n]*g*np.sin((p+1)*np.pi/4)*1.2
def kick(d=.32,f=48):t=T(d);return np.sin(2*np.pi*(f*t+(120)*(1-np.exp(-t*34))/34))*np.exp(-t*11)
def log(m,d=.5):t=T(d);f=hz(m);ph=2*np.pi*(f*t+f*.9*(1-np.exp(-t*28))/28);x=np.sin(ph)+.35*np.sin(2*ph)*np.exp(-t*18);return np.tanh(1.8*x)*np.exp(-t*5.5)*np.minimum(1,(d-t)*30)
def shaker(d=.05,f=7000):t=T(d);return filt(rng.standard_normal(len(t)),f,'high')*np.sin(np.pi*t/d)**1.5
def clap():
    t=T(.2);n=filt(rng.standard_normal(len(t)),[900,4200],'band');e=np.exp(-t*24)
    for o in(.011,.022):e+=np.where(t>o,np.exp(-(t-o)*60),0)*.6
    return n*e
def rim():t=T(.07);return(np.sin(2*np.pi*1700*t)+.6*np.sin(2*np.pi*820*t))*np.exp(-t*70)
def conga(f,d=.25):t=T(d);return np.sin(2*np.pi*(f*t+f*.3*(1-np.exp(-t*50))/50))*np.exp(-t*15)+filt(rng.standard_normal(len(t)),[1500,5000],'band')*np.exp(-t*120)*.4
def keys(ms,d):
    t=T(d);x=0
    for m in ms:f=hz(m);x=x+(np.sin(2*np.pi*f*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.25*np.sin(2*np.pi*f*2.003*t)*np.exp(-t*4))
    return x/len(ms)*np.exp(-t*1.7)*np.minimum(1,t*150)*np.minimum(1,(d-t)*12)
def pluck(m,d=.8,b=.5):
    f=hz(m);N=int(SR/f);n=int(d*SR);ex=np.zeros(n);ex[:N]=filt(rng.uniform(-1,1,N),5200,'low')
    a=np.zeros(N+2);a[0]=1;a[N]=-.994*b;a[N+1]=-.994*(1-b);y=lfilter([1],a,ex);t=T(d)[:n];return y*np.minimum(1,(d-t)*20)
def bass(m,d):t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9));return np.tanh(filt(x,700,'low')*1.4)*np.exp(-t*3)*np.minimum(1,(d-t)*60)*np.minimum(1,t*300)
def pop(f=520):t=T(.12);return np.sin(2*np.pi*(f*t+f*1.2*t*t/.12*.5))*np.exp(-t*32)*np.minimum(1,t*900)
def whoosh(d=.35):
    t=T(d);n=rng.standard_normal(len(t));e=np.sin(np.pi*(t/d)**1.6)**2;return(filt(n,[400,1800],'band')*(1-t/d)+filt(n,[1500,6500],'band')*(t/d))*e
def thud():t=T(.3);return np.sin(2*np.pi*(62*t+60*(1-np.exp(-t*40))/40))*np.exp(-t*14)+filt(rng.standard_normal(len(t)),900,'low')*np.exp(-t*45)*.7
def ding(m=88,d=1.1):t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))*np.exp(-t*4.5)*np.minimum(1,t*600)
def tick():t=T(.025);return filt(rng.standard_normal(len(t)),3000,'high')*np.exp(-t*230)
def verb(a,g):
    n=int(.9*SR);t=np.arange(n)/SR;from scipy.signal import fftconvolve
    o=a.copy()
    for c in(0,1):ir=filt(rng.standard_normal(n),[300,6000],'band')*np.exp(-t*6);ir/=np.sqrt((ir**2).sum());o[:,c]+=g*fftconvolve(a[:,c],ir)[:len(a)]
    return o
F=sys.argv[1]
if F=='a':
    D=18.5;m=Mix(D);mu=Mix(D);B=.5
    ch=[[57,64,67,71,72],[53,60,64,67,69],[60,64,67,71,74],[55,62,65,69,71]]
    for i in range(37):
        t=i*B;b=i%4;bar=int(t//2)
        full=(t>=4 and t<14) 
        if t<2.4:
            mu.add(shaker(),t,.10,.3);mu.add(shaker(),t+.25,.16,-.3)
            if b==0:mu.add(keys([57,64,72],1.9),t,.35)
        if full:
            mu.add(kick(),t,.62)
            for k in range(4):mu.add(shaker(),t+k*B/4+(.012 if k%2 else 0),[.07,.05,.17,.06][k],.35)
            if b==1 or b==3:mu.add(clap(),t,.2)
        if t>=4 and t<14 and b==0:
            c=ch[bar%4];mu.add(keys(c,1.0),t,.5,-.15);mu.add(keys(c,.9),t+.75,.36,.2)
            r=[45,41,48,43][bar%4]
            for o,n,g in((.25,r,.7),(.75,r+12,.45),(1.0,r,.6),(1.375,r+7,.5),(1.625,r,.62)):
                if t+o<13.75:mu.add(log(n),t+o,g*.72)
        if 14<=t<16.4 and b==0:mu.add(keys([57,64,67,72,76],3.2),t+.05,.6);mu.add(kick(),t+.05,.7);mu.add(log(45,.9),t+.05,.7)
    for i,t in enumerate((0,.18,.5,.8,1.05,1.28,1.48,1.66)):m.add(pop([430,560,480,620,520,660,540,720][i]),t,.42,(-.5,.5)[i%2])
    m.add(whoosh(.45),2.28,.55);m.add(pop(300),2.64,.6);m.add(whoosh(.4),3.0,.4)
    for t,g in((3.9,.5),(4.06,.5),(4.22,.5),(4.4,.95)):m.add(thud(),t,g)
    for h in(6,7.5,9,10.5):m.add(whoosh(.3),h-.29,.42);m.add(pop(560),h-1,.38)
    for i in range(7):m.add(tick(),6+i*.035,.5,-.6+i*.18)
    m.add(ding(81),6.08,.22);m.add(thud(),7.5,.8);m.add(ding(84),7.55,.2);m.add(thud(),9.2,.9);m.add(ding(88),9.22,.24);m.add(thud(),10.5,.7);m.add(ding(91),11.02,.34);m.add(ding(95),11.12,.26)
    for i in range(7):m.add(rim(),11.3+i*.25,.33,-.4+i*.13);m.add(tick(),11.3+i*.25,.4)
    m.add(whoosh(.5),13.72,.6);m.add(pop(420),14.3,.5);m.add(ding(84,2),14.35,.25)
if F=='b':
    D=17.6;m=Mix(D);mu=Mix(D);B=.55
    riff=[[65,69,72,77,76,72,69,72],[62,65,69,74,72,69,65,69],[58,65,70,74,72,70,65,70],[60,64,67,72,70,67,64,67]];rt=[41,38,34,36]
    for i in range(33):
        t=i*B;b=i%4;bar=i//4
        if t<14.2:
            for k in range(2):mu.add(pluck(riff[bar%4][b*2+k],.7),t+k*B/2+(.02 if k else 0),.42,-.35)
            if t>=2.2:
                for k in range(2):mu.add(pluck(riff[bar%4][(b*2+k+3)%8]+12,.4),t+k*B/2+B/4,.18,.45)
            for k,(f,g) in enumerate(((210,.3),(0,0),(320,.24),(260,.2))):
                if f:mu.add(conga(f),t+k*B/4,g,.3)
            for k in range(4):mu.add(shaker(.045,6000),t+k*B/4,[.13,.05,.09,.05][k],-.2)
            if b in(0,2) or t>=8.35:mu.add(kick(),t,.55)
            if b==0:mu.add(bass(rt[bar%4],.5),t,.55);mu.add(bass(rt[bar%4],.25),t+.825,.4)
            if b==2:mu.add(bass(rt[bar%4]+7,.4),t+.275,.45)
            if b in(1,3) and t>=2.2:mu.add(rim(),t,.24,.2)
    for n in(53,60,65,69,72):mu.add(pluck(n,3,.5),14.3+(n-53)*.004,.4)
    mu.add(kick(),14.3,.6);mu.add(bass(41,1.2),14.3,.5)
    m.add(ding(62,1.4),.05,.18);m.add(filt(whoosh(1.0),2500,'high'),.1,.7);m.add(whoosh(.45),1.8,.5)
    m.add(whoosh(.25),2.5,.25)
    for t0,t1,n in((2.85,3.85,12),(4.5,5.5,12)):
        for i in range(n):x=(i+.5)/n;x=(x/8)**.25 if x<.5 else 1-((1-x)/8)**.25;m.add(tick(),t0+(t1-t0)*x,.45,-.3+.6*x)
    for t in(6.6,7.45):m.add(pop(600),t,.55);m.add(ding(84),t+.1,.2)
    m.add(whoosh(.3),8.2,.4);m.add(thud(),8.45,.6);m.add(ding(77),8.75,.2);m.add(pop(520),10.1,.55);m.add(whoosh(.3),10.35,.4);m.add(ding(89),10.65,.3);m.add(ding(93),10.75,.24)
    for i in range(10):m.add(tick(),11.9+i*.07,.35)
    m.add(whoosh(.4),13.95,.5)
if F=='c':
    D=17;m=Mix(D);mu=Mix(D);B=.5
    bl=[(0,40),(.375,40),(.5,43),(.875,45),(1.0,40),(1.25,52),(1.5,38),(1.75,39)]
    def metal(f=2300):t=T(.35);return sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(16+9*i)) for i,r in enumerate((1,1.47,2.09,2.56)))/3
    for i in range(27):
        t=i*B;b=i%4
        if t<2:
            if i%2==0:mu.add(kick(),t,.6)
            mu.add(shaker(.05,5000),t+.25,.2)
        if 2<=t<13.4:
            mu.add(kick(),t,.68)
            if b%2:mu.add(clap(),t,.34)
            for k in range(4):mu.add(shaker(.04,8000),t+k/8,[.08,.07,.2,.07][k],.3)
            if b==0:
                for o,n in bl:
                    if t+o<13.35:mu.add(bass(n,.2),t+o,.62)
                if t>=5:
                    for o in(.25,.75,1.375):mu.add(keys([64,67,71,74],.16),t+o,.55,-.3)
    mu.add(kick(),13.75,.7);mu.add(bass(40,1.6),13.75,.6);mu.add(keys([52,64,67,71,76],3),13.75,.55)
    n=T(1.7);gr=filt(rng.standard_normal(len(n)),[700,3400],'band')*(.5+.5*np.sign(np.sin(2*np.pi*13*n)))*np.minimum(1,n*8)*np.minimum(1,(1.7-n)*20);m.add(gr,0,.3)
    for i in range(6):m.add(metal(1500+i*260),2+i*.5,.42,(-.4,.4)[i%2]);m.add(whoosh(.2),1.88+i*.5,.28)
    m.add(whoosh(.35),4.85,.4);m.add(pop(480),6.0,.6);m.add(whoosh(.35),6.3,.45);m.add(ding(76),6.65,.28);m.add(ding(83),6.75,.2);m.add(whoosh(.3),9.0,.4);m.add(thud(),9.25,.7)
    for i in range(8):m.add(tick(),9.95+i*.11,.3)
    m.add(whoosh(.3),11.05,.4);m.add(ding(88),11.5,.3);m.add(ding(91),11.6,.24)
    for i in range(12):m.add(tick(),12.2+i*.05,.35)
    m.add(whoosh(.4),13.35,.5)
x=verb(mu.a,.14)*.8+verb(m.a,.10)*.95;x=x[:int(D*SR)];e=np.minimum(1,(D-np.arange(len(x))/SR)/.7);x=np.tanh(x*.85)*e[:,None]
from scipy.io import wavfile;wavfile.write(f'snd/{F}_raw.wav',SR,(x/np.abs(x).max()*.9*32767).astype(np.int16))
