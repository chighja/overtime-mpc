import sys,math,json,glob
sys.path.insert(0,"/home/claude/overtime-mpc/presets/presets_over")
from base import mk
ROWS={
'A':"Brass Ensemble|Clavinet|Low Strings|Electric Piano|Rotary Organ|Flutes|Harpsichord|Rock Unison",
'B':"French Horns|Celeste|High Strings|Electronic Piano|Pipe Organ|Xa Chorus|Harp I|Calliope",
'AB':"Trumpet Ensemble|Harmonica|Strings I|Accordion|Filter Drone|Bag Pipes|Banjo|Rush Rezz",
'C':"Trumpets|Mellow Wow|Slow Strings|Resonance Sweep|Combo Organ|Double Reed|Farr's Funk|Pizzicato",
'AC':"Modern Horns|Bass|4-Pole Strings|Reed Piano|Perc Organ|Sax|Harp II|Oriental Unison",
'BC':"Tropical Horns|Rubber Clav|Strings II|Edge Piano|Hymn Organ|Recorder|Long Chimes|Unison Fear",
'ABC':"Comp Horns|Bells|Strings III|Soft Piano|Reed Organ|Vocal Wow|Marimbas|Terror",
'D':"F-Env Horns|S/H Fifths|Poly Port|Steel Drums|Square Mod|Comp Synth|Unison Port|Delay Mod",
'AD':"Tenth Decay|Sitar|Fiddle|Pulse Comp|PW Rezz|Comedy Comp|Jazz Solo|Earthquake",
'BD':"S/H Port Rezz|Conga|Strings IV|Funk Keys|Organ|Tremolo Rezz|Box O' Pups|Martian Hop",
'ABD':"Claps|Carillon|Solo Strings|Tuned Bees|Rezz Reeds|Three Way|Percussion|Chopper",
'CD':"Io|S/H PW|Strings V|Clarinet|Bright Drone|Solo Unison|Claves|Jet",
'ACD':"Water Wiggle|Water Piano|Slower Strings|Flanged Piano|Space Bugs|Taped Voices|Thunder|Pong"}
BOOK=['A','B','AB','AC','BC','ABC','D','AD','BD','ABD','CD','ACD']   # the book has no C group
def tm(v,lo,hi): return round(lo*(hi/lo)**(v/10.0),1)
def kv(a): return max(0.0,min(10.0,(a+143)/283*10))
def pit(a):
    if a<-100: return 0
    if a<-20: return min([0,5,7,12],key=lambda s:abs(s-(a+145)*0.12))
    return 24 if a<-5 else 36
def conv(d):
    k={n:kv(v[0]) for n,v in d['knobs'].items()}; A={n:v[0] for n,v in d['knobs'].items()}
    L={n:v>0.35 for n,v in d['leds'].items()}
    s1=pit(A['o1f']); s2=pit(A['o2f'])
    def rng(s):
        j=min(2,round(s/12)); return j,s-12*j
    j1,_=rng(s1); j2,r2=rng(s2); R=['16','8','4','2']
    rel=max(-12,min(12,r2-(s1-12*j1)))
    def wv(s,p): return ('s' if s else '')+('p' if p else '')
    w1=wv(L['o1_saw'],L['o1_pul']); w2=wv(L['o2_saw'],L['o2_pul'])
    if not w1 and not w2: w1=w2='s'
    shape='sh' if L['lfo_sh'] else ('sqr' if L['lfo_sq'] else 'tri')
    fd=k['lfo_fdep']/10; pd=k['lfo_pwdep']/10
    lp=round(25*fd,1) if (L['fd_o1'] or L['fd_o2']) else 0
    lfl=round(30*fd,1) if L['fd_flt'] else 0
    lpw=round(pd*85,1) if (L['pd_o1'] or L['pd_o2']) else 0
    gl=round(min(4.0,k['port']/10*4.0),1)
    fc=min(14000,round(120.0*(14000/120.0)**(k['fcut']/10)*(3.0 if L['track'] else 1.0))); em=k['fmod']/10*90
    if fc<=150 and em>30: fc,em=300,min(100,em*1.8)   # low cutoff + env sweep: too dark in this engine
    return dict(mode='uni' if L['unison'] else 'poly',glide=gl if gl>=0.2 else 0,det=12,
      o1=(R[1+j1],w1),o2=(R[1+j2],w2,rel,round(max(-22,min(22,A['detune']/135*22)),1)),
      pw=round(50-45*k['pw']/10,1),sync=bool(L['sync']),envo2=35 if L['fenv'] else 0,
      f=(fc,round(min(65,k['fres']/10*75),1),'4' if L['pole4'] else '2',round(em,1),100 if L['track'] else 40),
      vel=40,noise=35 if L['noise'] else 0,
      fe=(tm(k['fe_a'],1,10000),tm(k['fe_d'],3,8000),round(k['fe_s']*10,1),tm(k['fe_r'],3,8000)),
      ae=(tm(k['ae_a'],1,10000),tm(k['ae_d'],3,8000),round(k['ae_s']*10,1),tm(k['ae_r'],3,8000)),
      lfo=(shape,round(0.3*100**(k['lfo_rate']/10),2),0),lp=(lp,int(L['fd_o1']),int(L['fd_o2']),lfl,lpw),wh=(40,0))
if __name__=="__main__":
    out=[]
    for g in BOOK:
        pass
    panels=[]
    for n in range(5,53):
        for x in json.load(open(f"/tmp/xa/out/{n:02d}.json")): panels.append(x)
    assert len(panels)==96
    i=0
    for g in BOOK:
        for nm in ROWS[g].split('|'):
            d=conv(panels[i]); mk(**d); out.append((f"{g}{ROWS[g].split('|').index(nm)+1} {nm}",d)); i+=1
    json.dump(out,open("/home/claude/overtime-mpc/presets/presets_over/obxa_data.json","w"),indent=0)
    for nm,d in out[:12]: print(nm,d['o1'],d['o2'],d['f'],d['ae'],d['lp'],d['mode'])
