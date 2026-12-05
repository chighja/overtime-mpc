RNG={'16':0,'8':1,'4':2,'2':3}
MODE={'poly':0,'uni':1,'mono':2}
SH={'tri':0,'sqr':1,'sh':2}
RT={'room':0,'hall':1,'plate':2,'shim':3}; SP={12:0,7:1,19:2,24:3}
DIV=['1/64','1/32T','1/32','1/16T','1/16','1/8T','1/16D','1/8','1/4T','1/8D','1/4','1/2T','1/4D','1/2','1/2D','1/1','2/1']
def mk(mode='poly',glide=0,det=12,spr=50,bend=2,drift=35,
       o1=('8','s'),o2=('8','s',0,6),pw=50,sync=False,envo2=0,
       f=(3000,20,'2',40,50),vel=40,fe=(5,400,30,300),ae=(3,300,80,250),
       lfo=('tri',5,0),lp=(0,1,1,0,0),wh=(40,0),ch=None,dl=None,rv=None,vol=-6,noise=0):
    assert glide<=4,glide
    d={'kVolume':vol,'kMode':MODE[mode],'kGlide':glide,'kDetune':det,'kSpread':spr,'kBendRange':bend,'kDrift':drift,
       'kO1Range':RNG[o1[0]],'kO1Saw':int('s' in o1[1]),'kO1Pulse':int('p' in o1[1]),'kO1Tri':int('t' in o1[1]),'kNoise':noise,
       'kO2Range':RNG[o2[0]],'kO2Saw':int('s' in o2[1]),'kO2Pulse':int('p' in o2[1]),'kO2Tri':int('t' in o2[1]),'kO2Semi':o2[2],'kO2Detune':o2[3],
       'kPW':pw,'kSync':int(sync),'kEnvO2':envo2,
       'kCutoff':f[0],'kReso':f[1],'kFMode':0 if f[2]=='2' else 1,'kEnvAmt':f[3],'kKeyFollow':f[4],'kVelSens':vel,
       'kLfoShape':SH[lfo[0]],'kLfoRate':lfo[1],'kLfoDelay':lfo[2],
       'kLfoPitch':lp[0],'kLfoToO1':int(lp[1]),'kLfoToO2':int(lp[2]),'kLfoFilter':lp[3],'kLfoPW':lp[4],
       'kWheelPitch':wh[0],'kWheelFilter':wh[1]}
    for k,v in zip(('kFAttack','kFDecay','kFSustain','kFRelease'),fe): d[k]=v
    for k,v in zip(('kAAttack','kADecay','kASustain','kARelease'),ae): d[k]=v
    if ch: d.update(kChOn=1,kChSpeed=ch[0],kChDepth=ch[1],kChSpread=ch[2],kChIntensity=ch[3],kChMix=ch[4])
    if dl:
        d['kDlOn']=1
        if 'div' in dl: d['kDlSync']=1; d['kDlDiv']=DIV.index(dl['div'])
        else: d['kDlTime']=dl.get('t',350)
        d.update(kDlFeedback=dl.get('fb',35),kDlMix=dl.get('mix',30),kDlWidth=dl.get('wid',50),kDlDamp=dl.get('damp',8000))
    if rv:
        t,size,dec,pre,damp,mix=rv[:6]; shim=rv[6] if len(rv)>6 else 50; pit=rv[7] if len(rv)>7 else 12
        d.update(kRvOn=1,kRvType=RT[t],kRvSize=size,kRvDecay=dec,kRvPreDelay=pre,kRvDamp=damp,kRvMix=mix,kRvShimmer=shim,kRvShimPitch=SP[pit])
    return d
CH=(0.4,45,70,35,45); CH2=(0.7,35,80,40,40); CH3=(0.25,60,75,40,55)
