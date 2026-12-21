"""Names of the Mac system libraries the program links to, written as empty
stub files (.tbd), so a Mac program can be linked on Windows or Linux without
Apple's SDK. The stubs hold no Apple code: only the public library paths, which
the Mac itself uses to load the real ones.

  mac_stubs.py OUTDIR   (run in the project folder; reads `cargo tree`)
"""
import re, subprocess, sys
from pathlib import Path

out = Path(sys.argv[1])
reg = Path.home() / '.cargo' / 'registry' / 'src'
tree = set()
for t in ('aarch64-apple-darwin', 'x86_64-apple-darwin'):
    r = subprocess.run(['cargo', 'tree', '--target', t, '-e', 'normal', '--prefix', 'none'], capture_output=True, text=True, check=True)
    tree |= {'%s-%s' % (l.split()[0], l.split()[1][1:]) for l in r.stdout.splitlines() if len(l.split()) > 1 and l.split()[1].startswith('v')}
frameworks, libs = set(), set()
for c in sorted(tree):
    for d in reg.glob('*/' + c):
        for f in d.rglob('*.rs'):
            s = f.read_text(encoding='utf-8', errors='ignore')
            for m in re.finditer(r'link\(\s*name\s*=\s*"(\w+)"(?:\s*,\s*kind\s*=\s*"(\w+)")?', s):
                (frameworks if m[2] == 'framework' else libs).add(m[1])
            frameworks |= set(re.findall(r'rustc-link-lib=framework=(\w+)', s))
libs = {l for l in libs if l in ('objc', 'iconv', 'c++')} | {'objc', 'iconv'}
frameworks |= {'CoreFoundation', 'Foundation', 'AppKit', 'Security', 'SystemConfiguration'}
# frameworks that live on iPhone only, or inside another one
frameworks -= {'UIKit', 'OpenGLES', 'MobileCoreServices'}
VERSION_A = {'CoreFoundation', 'CoreGraphics', 'CoreText', 'CoreVideo', 'CoreMedia', 'CoreImage', 'CoreData', 'CoreServices', 'ApplicationServices', 'ColorSync',
             'Metal', 'MetalKit', 'QuartzCore', 'IOKit', 'IOSurface', 'OpenGL', 'Security', 'SystemConfiguration', 'Carbon', 'CloudKit', 'CoreLocation', 'Symbols',
             'UniformTypeIdentifiers', 'UserNotifications', 'CoreAudio', 'ImageIO'}


def tbd(name):
    return f"""--- !tapi-tbd
tbd-version:     4
targets:         [ x86_64-macos, arm64-macos ]
install-name:    '{name}'
current-version: 1
compatibility-version: 1
...
"""


for f in sorted(frameworks):
    v = 'C' if f in ('AppKit', 'Foundation') else 'A'
    d = out / 'System' / 'Library' / 'Frameworks' / f'{f}.framework'
    d.mkdir(parents=True, exist_ok=True)
    (d / f'{f}.tbd').write_text(tbd(f'/System/Library/Frameworks/{f}.framework/Versions/{v}/{f}'), newline='\n')
    if f not in VERSION_A | {'AppKit', 'Foundation'}:
        print('check', f)
(out / 'usr' / 'lib').mkdir(parents=True, exist_ok=True)
for l, p in {'objc': 'libobjc.A', 'iconv': 'libiconv.2', 'c++': 'libc++.1'}.items():
    if l in libs:
        (out / 'usr' / 'lib' / f'lib{l}.tbd').write_text(tbd(f'/usr/lib/{p}.dylib'), newline='\n')
print('frameworks', sorted(frameworks))
print('libraries', sorted(libs))
