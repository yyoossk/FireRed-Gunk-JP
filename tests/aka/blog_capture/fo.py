exec(open('/tmp/rc/base.py').read())
import walker
ed=sys.argv[1]; rom=ROM if ed=='n' else ROM151; st=POST if ed=='n' else '/tmp/rc/post151.ss'
g=new(st,rom=rom)
g.setvar(0x406A,0)
for f in (0x23C,0x23D,0x23E): pass
additem(g, 0x464, 0, 357 if False else 0, 0) if False else None
# かせき（かいのかせき 0x165）を だいじなもの に
sb=g.sb1(); 
for i in range(30):
    it=g.u16(sb+0x3B8+4*i)
    if it==0:
        sb2=g.u32(g.R['sb1']+4); key=g.u16(sb2+0xF20)
        for j,b in enumerate(struct.pack('<HH',0x165,1^key)): g.cmd(f'poke {sb+0x3B8+4*i+j:08X} {b:02X}')
        break
warp(g,12,4,12,4,wait=200); g.face('U'); g.run(10); g.tap('A')
P=g.R['party']; n0=g.u8(0x02023F89) if rom==ROM else None
for i in range(24):
    g.run(40); shot(g,f'fo_{ed}{i:02d}'); g.tap('A')
    if g.idle() and i>4: break
print(ed,'revive_state',g.u16(g.sb1()+0) if False else g.getvar(0x406A) if hasattr(g,'getvar') else '', 'idle',g.idle())
g.u8(0x02000000); g.close()
