"""Looks inside a finished Mac program (or the zip with the .app) without running it.

  check_mac.py PROGRAM_OR_ZIP
Prints, for each kind of Mac: oldest macOS, libraries loaded, symbols with no library, signature.
"""
import struct, sys, zipfile
from collections import Counter


def look(d, label):
    assert d[:4] == b'\xcf\xfa\xed\xfe', 'not a Mac program'
    ncmds = struct.unpack('<I', d[16:20])[0]
    at, libs, info, sym, minos = 32, [], {}, None, None
    for _ in range(ncmds):
        cmd, size = struct.unpack('<II', d[at:at + 8])
        c = d[at:at + size]
        k = cmd & 0x7fffffff
        if k in (0xC, 0x18, 0x1F):
            o = struct.unpack('<I', c[8:12])[0]
            libs.append(c[o:].split(b'\0')[0].decode() + (' (weak)' if k == 0x18 else ''))
        elif k == 2:
            sym = struct.unpack('<IIII', c[8:24])
        elif k == 0x32:
            v = struct.unpack('<I', c[12:16])[0]
            minos = f'{v >> 16}.{v >> 8 & 255}'
        elif k == 0x1D:
            info['signature bytes'] = struct.unpack('<I', c[12:16])[0]
        at += size
    print(f'== {label}: {len(d):,} bytes, macOS {minos}+, {info or "NOT SIGNED"}')
    for l in libs:
        print('   loads', l)
    symoff, n, stroff, _ = sym
    loose, per = [], Counter()
    for i in range(n):
        s, t, _, desc, _ = struct.unpack('<IBBHQ', d[symoff + 16 * i:symoff + 16 * i + 16])
        if t & 0xE0 or t & 0x0E or not t & 1:
            continue
        name = d[stroff + s:d.index(b'\0', stroff + s)].decode()
        lib = desc >> 8
        if lib in (0, 0xFE, 0xFF):
            loose.append(name)
        else:
            per[libs[lib - 1].rsplit('/', 1)[-1]] += 1
    print('   symbols per library', dict(per))
    print(f'   found when it starts ({len(loose)}):', ' '.join(sorted(loose)))


def program(b):
    if b[:4] == b'\xca\xfe\xba\xbe':
        for i in range(struct.unpack('>I', b[4:8])[0]):
            cpu, _, at, n, _ = struct.unpack('>IIIII', b[8 + 20 * i:28 + 20 * i])
            look(b[at:at + n], {0x0100000C: 'Apple chip', 0x01000007: 'Intel'}[cpu])
    else:
        look(b, 'one kind')


if zipfile.is_zipfile(sys.argv[1]):
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        for i in z.infolist():
            print(oct(i.external_attr >> 16), i.file_size, i.filename)
            if '/MacOS/' in i.filename and i.file_size:
                program(z.read(i))
else:
    program(open(sys.argv[1], 'rb').read())
