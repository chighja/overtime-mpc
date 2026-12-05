# "Alt" banks: my own programs designed from the factory titles (not decoded from any dump or book).
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools"))
from spec_ob import *
from spec_ob import OB8_MINE, OBX_MINE, _old_items, OBXA, OB8
from convxa import ROWS
POOL={n.lower():d for n,d in OBX_MINE}; POOL.update({n.lower():d for n,d in OB8_MINE})
AL={'electronic piano':'digital piano','harp i':'harp','bag pipes':'bagpipes','rubber clav':'rubber clavinet','perc organ':'percussive organ',
 'edge piano':'klink piano','unison port':'unison portamento','poly port':'poly portamento','funk keys':'funky keys','pw rezz':'pulse width rezz',
 'three way':'3 way','slower strings':'slow strings','bass':'bass 1','4-pole strings':'four pole strings 2','pulse comp':'triangle comp',
 'percussion':'harmonic percuss','claves':'clave','strings i':'string ensemble','strings ii':'strings 2','strings iii':'strings 3','strings iv':'strings 4',
 'strings v':'bright strings','trumpets':'trumpet','pulse width mod':'pulse width mod','organ':'hymn organ','reed organ':'combo organ','bright drone':'filter drone'}
NEW={
 'xa chorus':P('str',o1=('8','p'),o2=('8','p',0,12),pw=45,f=(2000,8,'2',15,55),ch=CH2),
 'harmonica':P('lead',mode='poly',glide=0,o1=('8','p'),pw=30,o2=('8','p',12,6),f=(2200,28,'2',20,70),ae=(25,200,92,160),lfo=('tri',5.4,400),lp=(5,1,1,0,0),noise=6),
 'accordion':P('org',o1=('8','s'),o2=('8','p',0,14),pw=35,f=(2600,10,'2',10,60),ae=(18,200,100,120),lfo=('tri',5.8,200),lp=(3,1,1,0,0)),
 'banjo':P('perc',o1=('8','p'),pw=18,o2=('8','s',12,4),f=(2800,22,'2',65,85),ae=(1,500,0,180)),
 'mellow wow':P('pad',o1=('8','t'),o2=('8','p',0,6),pw=30,f=(700,30,'2',40,35),fe=(260,900,45,500),ae=(120,500,90,500),lfo=('tri',0.6,0),lp=(0,1,1,30,0)),
 'pizzicato':P('perc',o1=('8','s'),o2=('8','s',0,5),f=(2600,10,'2',55,80),ae=(1,260,0,120)),
 'modern horns':P('horns',o1=('8','s'),o2=('8','s',0,7),f=(1100,10,'2',48,60),fe=(15,300,45,160),ae=(10,260,90,150)),
 'harp ii':P('perc',o1=('8','t'),o2=('4','p',0,3),pw=40,f=(3400,6,'2',45,85),ae=(1,1600,0,700),ch=CH),
 'oriental unison':P('lead',mode='uni',det=14,o1=('8','p'),pw=25,o2=('8','p',7,5),f=(2400,26,'2',40,70),ae=(8,300,90,260),lfo=('tri',5.0,500),lp=(6,1,1,0,0)),
 'unison fear':P('sfx',mode='uni',det=30,o1=('16','s'),o2=('8','s',6,20),f=(350,40,'4',45,30),fe=(900,2000,40,1200),ae=(300,900,90,1400),lfo=('sh',3.0,0),lp=(0,1,1,35,0),noise=10),
 'terror':P('sfx',mode='uni',det=35,o1=('16','s'),o2=('16','s',6,25),f=(300,55,'4',60,20),fe=(1500,3000,40,2500),ae=(500,1500,85,2500),lfo=('sh',6.0,0),lp=(25,1,1,40,0),noise=25),
 'f-env horns':P('horns',o1=('8','s'),o2=('8','s',0,6),f=(450,22,'2',85,50),fe=(120,500,25,260),ae=(30,300,90,220)),
 's/h fifths':P('sfx',mode='poly',o1=('8','s'),o2=('8','s',7,0),lfo=('sh',6.0,0),lp=(0,1,1,70,0),f=(1100,40,'2',25,50),ae=(4,300,85,220)),
 'tenth decay':P('perc',o1=('8','s'),o2=('4','s',4,3),f=(2600,14,'2',60,80),ae=(1,1400,0,500)),
 'comedy comp':P('lead',mode='poly',glide=0,o1=('8','p'),pw=15,o2=('8','p',0,10),f=(1800,32,'2',55,70),ae=(2,300,40,160),lfo=('tri',6.0,0),lp=(10,1,1,0,0)),
 'martian hop':P('sfx',mode='poly',o1=('8','s'),o2=('8','s',7,9),sync=True,envo2=50,f=(900,40,'2',50,40),lfo=('sqr',4.0,0),lp=(30,1,1,0,0),ae=(4,400,85,300)),
 'claps':P('perc',o1=('8','p'),pw=50,o2=('8','p',0,0),f=(1600,12,'2',50,50),fe=(1,160,0,60),ae=(1,180,0,80),noise=85),
 'tuned bees':P('sfx',mode='poly',o1=('4','s'),o2=('4','s',0,20),f=(3200,50,'2',20,70),lfo=('tri',9.0,0),lp=(20,1,1,0,0),ae=(6,300,90,200),noise=8),
 'rezz reeds':P('lead',mode='poly',glide=0,o1=('8','p'),pw=20,o2=('8','p',0,8),f=(1000,52,'2',50,60),ae=(14,250,90,180),lfo=('tri',5.0,300),lp=(3,1,1,0,0)),
 'io':P('sfx',mode='uni',det=18,o1=('8','s'),o2=('8','s',5,12),f=(700,45,'2',55,40),lfo=('tri',0.3,0),lp=(0,1,1,40,0),fe=(1200,2200,30,1400),ae=(400,900,88,1200)),
 's/h pw':P('sfx',mode='poly',o1=('8','p'),pw=30,o2=('8','p',0,7),lfo=('sh',6.0,0),lp=(0,1,1,0,90),f=(1600,20,'2',30,60),ae=(6,400,88,260)),
 'clarinet':P('lead',mode='poly',glide=0,o1=('8','p'),pw=50,o2=('8','p',12,3),f=(1300,14,'2',25,70),ae=(30,250,92,160),lfo=('tri',5.0,500),lp=(4,1,1,0,0)),
 'solo unison':P('lead',mode='uni',det=12,o1=('8','s'),o2=('8','s',0,10),f=(2300,24,'4',40,70),ae=(4,300,92,240),lfo=('tri',5.4,400),lp=(6,1,1,0,0)),
 'space bugs':P('sfx',mode='poly',o1=('8','s'),o2=('4','s',7,5),sync=True,envo2=70,lfo=('sh',8.0,0),lp=(0,1,1,45,0),f=(1500,45,'2',40,40),ae=(30,600,60,500)),
 'taped voices':P('pad',o1=('8','t'),o2=('8','p',0,9),pw=35,f=(1100,28,'2',25,45),lfo=('tri',0.5,0),lp=(2,1,1,40,0),ae=(150,600,85,900),fe=(200,800,50,600),noise=6),
 'pong':P('perc',o1=('8','t'),o2=('8','t',0,0),f=(900,10,'2',60,40),fe=(1,200,0,100),ae=(1,500,0,250),glide=0),
 'water piano':P('pno',o1=('8','t'),o2=('4','p',0,8),f=(3000,14,'2',45,80),ae=(1,1800,0,600),lfo=('tri',3.5,0),lp=(0,1,1,18,0),ch=CH),
}
def look(n):
    k=n.lower(); k=AL.get(k,k)
    if k in NEW: return NEW[k]
    if k in POOL: return POOL[k]
    raise KeyError(n)
XA=[(f"{g}{i+1} {n}",look(n)) for g in ROWS for i,n in enumerate(ROWS[g].split('|'))]
OB8A=[(n,d) for n,d in OB8_MINE]
BANKS=[("OBXa",XA),("OB8",OB8A),("Original",_old_items)]
