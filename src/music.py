import numpy as np,wave
sr=44100;D=36.2;N=int(sr*D);o=np.zeros(N+sr*2);b=.5;rng=np.random.default_rng(1)
def add(t,x,g):
    i=int(t*sr);x=x[:len(o)-i];o[i:i+len(x)]+=g*x
def T(d):return np.arange(int(sr*d))/sr
f=lambda m:440*2**((m-69)/12)
def pl(m,d=.5):
    t=T(d);return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(5+3*k))/k for k in(1,2,3,4))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
t=T(.25);kick=np.sin(2*np.pi*(50*t+9*(1-np.exp(-t*22))))*np.exp(-t*14)
t=T(.16);n=rng.standard_normal(len(t));clap=np.diff(n,prepend=0)*np.exp(-t*30)
t=T(.05);hat=np.diff(rng.standard_normal(len(t)),n=2,prepend=[0,0])*np.exp(-t*90)
C=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
M=[[76,None,79,76,None,74,72,None],[74,None,79,74,None,71,74,None],[76,None,81,79,None,76,72,None],[77,None,76,74,None,72,74,79]]
for bar in range(18):
    r,ch=C[bar%4];T0=bar*2
    if bar==17:r,ch=C[0]
    for q in range(4):
        add(T0+q*b,kick,.55)
        if q%2:add(T0+q*b,clap,.1)
        add(T0+q*b+.25,hat,.035)
        for m in ch:add(T0+q*b+.25,pl(m,.3),.07)
        add(T0+q*b,pl(r,.45),.26)
    if bar>0:
        for i,m in enumerate(M[bar%4]):
            if m and bar<17:add(T0+i*.25,pl(m),.15)
x=np.tanh(o[:N]*1.1);x*=.7/abs(x).max();x[-sr:]*=np.linspace(1,0,sr)
w=wave.open('m.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes())
