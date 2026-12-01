exec(open('/tmp/rc/base.py').read())
g=Game('jp', None, rom=ROM)
for i in range(30): g.run(60)
for i in range(40):
    g.run(3); shot(g,f'tt{i:02d}')
g.close()
