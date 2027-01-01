exec(open('mlib.py').read())
# 2 Cafe: lo-fi half-time groove, electric piano 7ths, mellow bass, guzheng licks
ch=[([59,62,66,69,73],35),([55,59,62,66,69],31),([50+12,66,69,73,76],38),([57,61,64,66,71],33)]
sw=.045
t=tt(32);put(flt(rng.normal(size=len(t)),[900,6000],'band')*.012+np.where(rng.random(len(t))>.99992,rng.uniform(-1,1,len(t)),0)*.18,0,.5)
for t0,(c,b) in zip((0,2),(ch[0],ch[1])):
    for m in c:put(epiano(m,2.1),t0,.30,-.1,send=.25)
for t,m in zip([0,.5,1,1.5,2,2.25,2.5,2.75],[66,69,71,74,71,74,78,81]):put(zheng(m,1.6,.45,1),t,.36,.2,send=.4);put(rim(),t,.22,send=.2)
for m in ch[2][0]:put(epiano(m,2.1),4,.34,send=.3)
put(bass(26+12,1.2),4,.6,b='bass');put(kick(),4,.7)
for j,m in enumerate([62,66,69,71,74,78,81,83]):put(zheng(m,1,.3),5.25+j*.09,.24,-.4+j*.1,send=.4)
for i in range(4):put(clap(),5.5+i*.125,.16+.06*i)
lick=[[(.5,78),(.75,76),(1.25,74)],[(1,71),(1.5,74)],[(.25,81),(.75,78),(1.5,76)],[(1,76),(1.25,74),(1.5,71)]]
for b in range(3,14):
    t0=b*2;c,bs=ch[(b-3)%4];q=b in(9,10)
    for o,g in((0,.33),(.75+sw,.2),(1.5,.22)):
        for m in c:put(epiano(m,1.3 if o else 1.9),t0+o,g,-.12,send=.22)
    for o,g in((0,.85),(.75+sw,.55),(1.375+sw,.6)):
        if q and o:continue
        put(kick(),t0+o,g*.85);k=int((t0+o)*sr);L=int(.25*sr);duck[k:k+L]=np.minimum(duck[k:k+L],.5+.5*np.linspace(0,1,L))
    for o in(.5,1.5):put(clap(),t0+o,.42,send=.22);put(rim(),t0+o,.35)
    for i in range(8):put(hat(.03),t0+i*.25+(sw if i%2 else 0),.24 if i%2==0 else .15,.25)
    put(hat(.12),t0+1.75+sw,.18,.25)
    for o,m,d in((0,bs,.65),(.75+sw,bs,.3),(1,bs+7 if bs<36 else bs-5,.35),(1.5,bs+12,.3)):put(bass(m,d),t0+o,.62,b='bass')
    for o,m in lick[(b-3)%4]:put(zheng(m+(12 if b in(12,13) and m<76 else 0),1.3,.45,1),t0+o+(sw if (o*4)%2 else 0),.46,.25,send=.4)
sfx(.6,False)
for m in [50,57,62,66,69,73,76]:put(epiano(m,3.6),28,.34,send=.5)
put(pad([50,57,62,66,69,73],3.9),28,.75,send=.5)
put(bass(38,1.6),28,.7,b='bass');put(kick(),28,.8)
for o,m in((.5,74),(.75,78),(1,81),(1.5,85),(2,86)):put(zheng(m,2.5,.35,1),28+o,.36,.2,send=.6)
finish('cafe',.62,1.15,1.1)
