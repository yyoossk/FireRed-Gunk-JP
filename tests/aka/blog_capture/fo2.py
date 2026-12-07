exec(open('/tmp/rc/base.py').read())
import walker
ed,sc=sys.argv[1],sys.argv[2]; rom=ROM if ed=='n' else ROM151; st=POST if ed=='n' else '/tmp/rc/post151.ss'
g=new(st,rom=rom)
HEL,DOM,AMB=0x273,0x272,0x25E; RH,RD,RA=0x2ED,0x2EC,0x2EE
def key(item):
    sb=g.sb1()
    for i in range(30):
        if g.u16(sb+0x3B8+4*i)==0:
            k=g.u16(g.u32(g.R['sb1']+4)+0xF20)
            for j,b in enumerate(struct.pack('<HH',item,1^k)): g.cmd(f'poke {sb+0x3B8+4*i+j:08X} {b:02X}')
            return
def has(item):
    sb=g.sb1(); return any(g.u16(sb+0x3B8+4*i)==item for i in range(30))
for f in (HEL,DOM,AMB,RH,RD,RA): g.setflag(f,False)
g.setvar(0x406A,0); g.setvar(0x4069,0)
if sc=='A':   # かいのカセキ ふっかつ ずみ、こはく、てもち 6ぴき → パソコン
    g.setflag(HEL); g.setflag(RH); g.setflag(AMB); key(354)
    while g.u8(0x02023F89)<6: givemon(g,19,5)
elif sc=='B': # こうらのカセキ（こはく ふっかつ ずみ）
    g.setflag(DOM); g.setflag(AMB); g.setflag(RA); key(358)
elif sc=='C': # まえの セーブ：わたして まち（state 1）
    g.setflag(HEL); g.setvar(0x406A,1); g.setvar(0x4069,1)
elif sc=='D': # ぜんぶ ふっかつ ずみ
    g.setflag(DOM); g.setflag(AMB); g.setflag(RD); g.setflag(RA)
elif sc=='E': # 2つ もっていて（かいのカセキ・こはく）、つづけて 2かい
    g.setflag(HEL); g.setflag(AMB); key(357); key(354)
elif sc=='F': # 151：2つ もらって、かいのカセキ・こはく ふっかつ ずみ、こうらのカセキ が のこっている
    g.setflag(HEL); g.setflag(DOM); g.setflag(AMB); g.setflag(RH); g.setflag(RA); key(358)
elif sc=='G': # 3つ ぜんぶ もっていて、つづけて 4かい（3つ ふっかつ → さいごは もう ない）
    g.setflag(HEL); g.setflag(DOM); g.setflag(AMB); key(357); key(358); key(354)
n0=g.u8(0x02023F89)
def talk(tag,rounds=1):
    for r in range(rounds):
        for t in range(8):
            warp(g,12,4,12,4,wait=200); g.run(30); g.face('U'); g.run(20); g.tap('A'); g.run(20)
            if g.script_running(): break
        for i in range(30):
            g.run(40); shot(g,f'f2_{ed}{sc}{tag}{r}_{i:02d}'); 
            if g.idle() and i>2: break
            g.tap('A')
if sc=='C':
    talk('c'); print('after talk1 state',g.getvar(0x406A))
    warp(g,12,1,6,6,wait=200)  # けんきゅうじょ の いりぐち へ
    print('after leave state',g.getvar(0x406A))
    talk('c2')
else:
    talk('x', {'B':2,'E':2,'F':2,'G':4}.get(sc,1))
print(ed,sc,'party',n0,'->',g.u8(0x02023F89),'state',g.getvar(0x406A),'rev H/D/A',g.getflag(RH),g.getflag(RD),g.getflag(RA),'items H/D/A',has(357),has(358),has(354),'idle',g.idle())
g.close()
