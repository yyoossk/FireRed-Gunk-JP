exec(open('/tmp/rc/base.py').read())
ed=sys.argv[1]; rom=ROM if ed=='n' else ROM151; st=POST if ed=='n' else '/tmp/rc/post151.ss'
g=new(st,rom=rom)
g.teleport('INDIGO_PLATEAU_POKEMON_CENTER_1F',2,7); g.run(60); g.face('L'); g.run(20)
g.tap('A'); g.run(60); g.tap('A'); g.run(80); shot(g,f'sk_{ed}list')
for row,tag in ((1,'b'),(2,'c')):
    g.cmd('tap D 1'); g.run(8)
    g.tap('A'); g.run(40); shot(g,f'sk_{ed}{tag}0')
    g.cmd('tap U 1'); g.run(8); g.cmd('tap U 1'); g.run(8)   # 3こ
    g.tap('A'); g.run(50); g.tap('A'); g.run(60)   # はい
    for i in range(4):
        g.run(40); shot(g,f'sk_{ed}{tag}m{i}'); g.tap('A')
    g.run(40); g.tap('A'); g.run(40); shot(g,f'sk_{ed}{tag}1'); g.tap('B'); g.run(50)
g.u8(0x02000000); g.close()
g=new(st,rom=rom); warp(g,10,1,2,6,wait=200); g.face('L'); g.run(10); g.tap('A'); g.run(50); g.tap('A'); g.run(60); shot(g,f'sk_{ed}tm'); g.u8(0x02000000); g.close()
