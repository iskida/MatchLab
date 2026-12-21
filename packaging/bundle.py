"""Makes the Linux and Mac packages out of finished programs, on any computer.

  bundle.py linux  PROGRAM OUTDIR VERSION
  bundle.py macapp ARM_PROGRAM INTEL_PROGRAM APPDIR VERSION   (the .app folder, to be signed)
  bundle.py maczip APPDIR OUTFILE
"""
import gzip, io, lzma, os, plistlib, struct, sys, tarfile, time, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = 'Iskida MatchLab'
BIN = 'iskida_matchlab'
NOW = int(time.time())

DESKTOP = f'''[Desktop Entry]
Type=Application
Name={NAME}
Comment=Volleyball scouting and statistics
Exec={BIN} %f
Icon={BIN}
Terminal=false
Categories=Sports;Utility;
'''

INSTALL = f'''#!/bin/sh
# Installs {NAME} for this user, without the administrator password.
# ./install.sh --remove takes it away again; your matches are kept.
set -e
here=$(cd "$(dirname "$0")" && pwd)
data="${{XDG_DATA_HOME:-$HOME/.local/share}}"
bin="$HOME/.local/bin/{BIN}"
menu="$data/applications/{BIN}.desktop"
icon="$data/icons/hicolor/128x128/apps/{BIN}.png"
if [ "$1" = "--remove" ]; then
  rm -f "$bin" "$menu" "$icon"
  echo "{NAME}: removed"
  exit 0
fi
mkdir -p "$(dirname "$bin")" "$(dirname "$menu")" "$(dirname "$icon")"
install -m 755 "$here/{BIN}" "$bin"
install -m 644 "$here/{BIN}.png" "$icon"
sed "s|^Exec=.*|Exec=\\"$bin\\" %f|" "$here/{BIN}.desktop" > "$menu"
echo "{NAME}: installed, look for it in the applications menu"
'''


def tar_of(files, dirs=()):
    """uncompressed tar from (name, bytes, mode)"""
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w', format=tarfile.GNU_FORMAT) as t:
        for d in dirs:
            i = tarfile.TarInfo(d)
            i.type, i.mode, i.mtime, i.uname, i.gname = tarfile.DIRTYPE, 0o755, NOW, 'root', 'root'
            t.addfile(i)
        for n, data, mode in files:
            i = tarfile.TarInfo(n)
            i.size, i.mode, i.mtime, i.uname, i.gname = len(data), mode, NOW, 'root', 'root'
            t.addfile(i, io.BytesIO(data))
    return b.getvalue()


def parents(names):
    out = set()
    for n in names:
        p = n.rsplit('/', 1)[0]
        while p != '.':
            out.add(p)
            p = p.rsplit('/', 1)[0]
    return ['.'] + sorted(out)


def linux(prog, out, version):
    exe = Path(prog).read_bytes()
    assert exe[:4] == b'\x7fELF', 'not a Linux program'
    icon = (HERE / 'icon_128.png').read_bytes()
    os.makedirs(out, exist_ok=True)
    files = [
        (f'./usr/bin/{BIN}', exe, 0o755),
        (f'./usr/share/applications/{BIN}.desktop', DESKTOP.encode(), 0o644),
        (f'./usr/share/icons/hicolor/128x128/apps/{BIN}.png', icon, 0o644),
    ]
    control = f'''Package: iskida-matchlab
Version: {version}
Architecture: amd64
Maintainer: Iskida <noreply@localhost>
Installed-Size: {sum(len(f[1]) for f in files) // 1024 + 1}
Depends: libc6 (>= 2.31), libgl1, libegl1, libx11-6, libx11-xcb1, libxcursor1, libxi6, libxrandr2, libxkbcommon0, libxkbcommon-x11-0
Recommends: xdg-desktop-portal, xdg-utils, fonts-dejavu-core
Section: misc
Priority: optional
Description: {NAME}
 Volleyball scouting, statistics and AI questions about the match.
'''
    parts = [
        ('debian-binary', b'2.0\n'),
        ('control.tar.xz', lzma.compress(tar_of([('./control', control.encode(), 0o644)], ['.']))),
        ('data.tar.xz', lzma.compress(tar_of(files, parents([f[0] for f in files])))),
    ]
    deb = b'!<arch>\n'
    for n, d in parts:
        deb += f'{n:<16}{NOW:<12}{0:<6}{0:<6}{"100644":<8}{len(d):<10}`\n'.encode() + d + (b'\n' if len(d) % 2 else b'')
    p = Path(out) / f'IskidaMatchLab-{version}-Linux.deb'
    p.write_bytes(deb)
    d = f'IskidaMatchLab-{version}'
    tgz = tar_of([
        (f'{d}/{BIN}', exe, 0o755), (f'{d}/install.sh', INSTALL.encode(), 0o755),
        (f'{d}/{BIN}.desktop', DESKTOP.encode(), 0o644), (f'{d}/{BIN}.png', icon, 0o644)], [d])
    q = Path(out) / f'IskidaMatchLab-{version}-Linux.tar.gz'
    q.write_bytes(gzip.compress(tgz, 9))
    print(p, q)


def fat(arm, intel):
    """one program for both kinds of Mac"""
    parts = [(0x0100000C, 0, Path(arm).read_bytes()), (0x01000007, 3, Path(intel).read_bytes())]
    head, body, at = struct.pack('>II', 0xCAFEBABE, 2), b'', 1 << 14
    out = bytearray()
    for cpu, sub, d in parts:
        assert d[:4] == b'\xcf\xfa\xed\xfe' and struct.unpack('<I', d[4:8])[0] == cpu, 'not a Mac program'
        head += struct.pack('>IIIII', cpu, sub, at, len(d), 14)
        body += d + b'\0' * (-len(d) % (1 << 14))
        at = (1 << 14) + len(body)
    out += head + b'\0' * ((1 << 14) - len(head)) + body
    return bytes(out)


def icns():
    """Mac icon from the pictures inside icon.ico"""
    b = (HERE / 'icon.ico').read_bytes()
    pics = {}
    for i in range(struct.unpack('<H', b[4:6])[0]):
        e = b[6 + 16 * i:22 + 16 * i]
        n, at = struct.unpack('<II', e[8:16])
        pics[e[0] or 256] = b[at:at + n]
    body = b''
    for kind, size in [(b'icp4', 16), (b'icp5', 32), (b'ic11', 32), (b'ic12', 64), (b'ic07', 128), (b'ic13', 256), (b'ic08', 256)]:
        body += kind + struct.pack('>I', len(pics[size]) + 8) + pics[size]
    return b'icns' + struct.pack('>I', len(body) + 8) + body


def macapp(arm, intel, app, version):
    c = Path(app) / 'Contents'
    (c / 'MacOS').mkdir(parents=True, exist_ok=True)
    (c / 'Resources').mkdir(exist_ok=True)
    (c / 'MacOS' / BIN).write_bytes(fat(arm, intel))
    (c / 'Resources' / 'icon.icns').write_bytes(icns())
    (c / 'PkgInfo').write_bytes(b'APPL????')
    (c / 'Info.plist').write_bytes(plistlib.dumps({
        'CFBundleName': NAME, 'CFBundleDisplayName': NAME, 'CFBundleExecutable': BIN,
        'CFBundleIdentifier': 'it.iskida.matchlab', 'CFBundleIconFile': 'icon',
        'CFBundlePackageType': 'APPL', 'CFBundleInfoDictionaryVersion': '6.0',
        'CFBundleShortVersionString': version, 'CFBundleVersion': version,
        'CFBundleDevelopmentRegion': 'en', 'CFBundleLocalizations': ['it', 'en', 'de', 'es', 'pl', 'fr'],
        'LSMinimumSystemVersion': '11.0', 'NSHighResolutionCapable': True,
        'LSApplicationCategoryType': 'public.app-category.sports',
        'NSLocalNetworkUsageDescription': 'Shows the match to the bench on the same network.',
    }))
    print(app)


def maczip(app, out):
    app = Path(app)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in [app, *sorted(app.rglob('*'))]:
            n = p.relative_to(app.parent).as_posix()
            i = zipfile.ZipInfo(n + ('/' if p.is_dir() else ''), time.localtime(NOW)[:6])
            i.create_system = 3  # keeps the permission to run on the Mac
            if p.is_dir():
                i.external_attr = 0o40755 << 16
                z.writestr(i, b'')
            else:
                i.external_attr = (0o100755 if p.parent.name == 'MacOS' else 0o100644) << 16
                i.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(i, p.read_bytes())
    print(out)


if __name__ == '__main__':
    {'linux': linux, 'macapp': macapp, 'maczip': maczip}[sys.argv[1]](*sys.argv[2:])
