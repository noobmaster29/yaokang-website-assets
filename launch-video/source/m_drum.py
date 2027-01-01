exec(open('mlib.py').read())
# 3 Festival: big ensemble drums, string ostinato, guzheng lead
ch=[[47,54,59,62],[43,50,59,62],[50,57,62,66],[45,52,57,64]]
def hit(t,g=1):put(taiko(55,1.3),t,.8*g,-.1,send=.35);put(taiko(72,.9),t+.006,.45*g,.3,send=.35)
for t in(0,.5,1,1.5,2,2.5):hit(t,.6)
for t,m in zip([0,.5,1,1.5,2,2.25,2.5,2.75],[59,62,66,69,71,74,78,81]):put(zheng(m,1.6,.3,1),t,.45,send=.5);put(stac([m-12,m-24],.3),t,.4,-.2,send=.3)
for i in range(8):put(taiko(90,.35),3+i*.125,.15+.06*i,(-1)**i*.3,send=.3)
put(riser(1),3,.4);hit(4,1.1);put(gong(4),4,.7,send=.4);put(pad([43,50,59,62],2.1),4,.7,send=.3)
for j in range(16):put(zheng([74,78][j%2],.5,.2),4.1+j*.055,.10+.008*j,.2,send=.5)
for i in range(8):put(taiko(84,.35),5+i*.125,.18+.07*i,(-1)**i*.35,send=.3)
for j,m in enumerate([59,62,64,66,69,71,74,76,78,81,83,86]):put(zheng(m,1.2,.2),5.2+j*.064,.18+.014*j,-.5+j*.09,send=.5)
mel=[[(0,78),(.5,81),(.75,78),(1,76),(1.5,74)],[(0,71),(.5,74),(1,76),(1.5,78)],[(0,81),(.5,83),(1,81),(1.25,78),(1.5,76)],[(0,76),(.5,78),(1,76),(1.5,71)]]
for b in range(3,14):
    t0=b*2;c=ch[(b-3)%4];q=b in(9,10);big=b>=12
    for o,g in((0,1),(.75,.6),(1,.85),(1.5,.55),(1.75,.5)):
        if 16.6<t0+o<17:continue
        if q and o not in(0,1):continue
        put(taiko(55,1.1),t0+o,.72*g,-.15,send=.3)
    for i in range(16):
        g=[.3,.1,.18,.12,.26,.1,.22,.14][i%8]*(.5 if q else 1)
        if not 16.7<t0+i*.125<17:put(taiko(104,.28),t0+i*.125,g,.4*(-1)**i,send=.25);
    for o in(.5,1.5):put(clap(),t0+o,.3 if q else .5,send=.35);put(rim(),t0+o,.35,send=.3)
    for i in range(8):put(stac([c[0]+12,c[1]+12,c[2+(i%4>1)]+12]),t0+i*.25,.42 if i%2==0 else .26,-.3+.6*(i%2),send=.25)
    put(pad([x+12 for x in c],2.1),t0,.45,send=.35)
    for i in(0,1):put(bass(c[0]-12 if c[0]>45 else c[0],.8),t0+i,.55,b='bass')
    for o,m in mel[(b-3)%4]:
        if 16.6<t0+o<17:continue
        put(zheng(m,1.6,.35,1),t0+o,.55,.1,send=.45);put(zheng(m-12,1.4,.3),t0+o+.012,.28,-.2,send=.3)
        if big:put(stac([m,m-12],.3),t0+o,.38,.2,send=.3)
put(gong(3),6,.5,send=.3);put(gong(3),24,.55,send=.3);hit(17.08,1.1);hit(24.7,1)
for i in range(8):put(taiko(84,.35),27+i*.125,.2+.07*i,(-1)**i*.35,send=.3)
sfx(.7,False)
hit(28,1.3);put(gong(4.5),28,1,send=.5);put(pad([50,57,62,66,69],3.2),28,.8,send=.5)
for j,m in enumerate([50,57,62,66,69,74,78,81,86]):put(zheng(m,3.5,.2,1),28+j*.05,.4,-.4+j*.1,send=.6)
finish('drum',.62,1.15,1.25)
