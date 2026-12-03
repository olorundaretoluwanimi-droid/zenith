# index.html = the series engine base (tools/base.html) + tools/count.js (Episode 8: the countdown)
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = open(os.path.join(D, 'tools/base.html'), encoding='utf-8').read()
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(b + open(os.path.join(D, 'tools/count.js'), encoding='utf-8').read())
