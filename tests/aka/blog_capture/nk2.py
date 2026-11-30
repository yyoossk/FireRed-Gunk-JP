exec(open('/tmp/rc/base.py').read())
import walker
ed=sys.argv[1]; mode=sys.argv[2]; rom=ROM if ed=='n' else ROM151; st=POST if ed=='n' else '/tmp/rc/post151.ss'
tag=f'nk_{ed}{mode}'
g=new(st,rom=rom)
if mode=='opt':
    menu_go(g,5); g.tap('A'); g.run(90); shot(g,tag+'0')
    for i in range(9): g.cmd('tap D 1'); g.run(8); shot(g,f'{tag}r{i+1}')
    g.cmd('tap R 1'); g.run(10); shot(g,tag+'1')
    g.cmd('tap D 1'); g.run(8); shot(g,tag+'wrap')      # 1ページめへ もどる
    g.tap('r'); g.run(20); shot(g,tag+'shoulder')        # R で 2ページめ
    g.tap('l'); g.run(20); shot(g,tag+'shoulder2')       # L で 1ページめ
    g.tap('B'); g.run(120); print(tag,'flag',g.getflag(0x4AD))
elif mode in ('skip','ask','full'):
    if mode!='ask': g.setflag(0x4AD,True)
    P=g.R['party']
    if mode=='full':
        for k in range(6): givemon(g,16)
    print(tag,'party',g.u8(0x02023F89) if rom==ROM else '')
    additem(g, 0x430, 0, 1, 5)   # マスターボール
    wild(g,19,3)
    for i in range(100):
        if g.u32(g.R['bcf'])==g.R['act']: break
        g.tap('B'); g.run(10)
    g.run(20); g.cmd('tap R 1'); g.run(8); g.tap('A'); g.run(90)   # バッグ
    for i in range(4): g.cmd('tap R 1'); g.run(40)
    shot(g,tag+'bag')
    g.tap('A'); g.run(30); g.tap('A'); g.run(60)
    for i in range(40):
        g.run(30); shot(g,f'{tag}_{i:02d}')
        if not g.in_battle(): break
        if i>12 and i<22: g.tap('A')
        if i>=22 and i%4==0: g.tap('A')
    print(tag,'gJpNickSkip?')
    print(tag,'end inbattle',g.in_battle())
else:  # fossil
    warp(g,10,22 if False else 0,0,0,wait=10); g.close()
g.u8(0x02000000); g.close()
