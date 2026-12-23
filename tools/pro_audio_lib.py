#!/usr/bin/env python3
"""Shared helpers for the pro audio generators (pro_audio_amps.py, pro_audio_mix.py, pro_audio_dante.py).

House rules for these files
  - Speaker outputs are type 'Analog audio' so amplifier channels can be cabled to the app's speaker end points.
  - Dante ports are type 'Dante/AES67' and the entry carries `dante` {tx, rx} (channels sent and received).
  - Milan / AVB / control ports are type 'Ethernet', with the use in the port name.
  - depthMm is always given when the maker publishes it (the app's side views use it).
  - `verified` is True only when ports and size come from the maker's sheet, manual or product page. 'Check:' in the
    notes marks anything that could not be confirmed."""
import json, os
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'catalogue')
AN, AES, MADI, DAN, ETH, FIB, SFP, WC, OTH, PWR, USB, GP, RS, RFT, AES50 = (
    'Analog audio', 'AES/EBU', 'MADI audio', 'Dante/AES67', 'Ethernet', 'Fibre', 'SFP', 'Word clock', 'Other', 'Power',
    'USB', 'GPIO', 'RS-232', 'RF', 'AES50')
EB, NL4, NL8 = 'Euroblock', 'speakON NL4', 'speakON NL8'

def g(face, d, t, c, n, p): return dict(face=face, dir=d, type=t, connector=c, count=n, prefix=p)
def R(*a): return g('rear', *a)
def F(*a): return g('front', *a)
def face(f, *ports):
    """Same ports, on another face."""
    return [dict(p, face=f) for p in ports]

MDIN = 'MIDI DIN'
# the connectors that turn up on nearly every unit
def MIC(n, p='Mic/Line In', c='XLR3F'): return R('in', AN, c, n, p)
def AIN(n, p='Analogue In', c='XLR3F'): return R('in', AN, c, n, p)
def AOUT(n, p='Analogue Out', c='XLR3M'): return R('out', AN, c, n, p)
def LINK(n, p='Analogue Link', c='XLR3M'): return R('out', AN, c, n, p)
def AESI(n, p='AES In', c='XLR3F'): return R('in', AES, c, n, p)
def AESO(n, p='AES Out', c='XLR3M'): return R('out', AES, c, n, p)
def SPK(n, p='Speaker Out', c=NL4): return R('out', AN, c, n, p)
def DANTE(n=2, c='RJ45', p=None): return R('io', DAN, c, n, p or ('Dante Pri/Sec' if n == 2 else 'Dante'))
def LAN(n=1, p='Network', c='RJ45'): return R('io', ETH, c, n, p)
def GPIO(n=1, p='GPIO', c=EB): return R('io', GP, c, n, p)
def AC(c='IEC C14', n=1, p='AC In'): return R('in', PWR, c, n, p)
def WCK(i=1, o=1):
    p = []
    if i: p.append(R('in', WC, 'BNC', i, 'Word Clock In'))
    if o: p.append(R('out', WC, 'BNC', o, 'Word Clock Out'))
    return p
def COAXM(i=1, o=1):
    p = []
    if i: p.append(R('in', MADI, 'BNC', i, 'MADI In'))
    if o: p.append(R('out', MADI, 'BNC', o, 'MADI Out'))
    return p
def PH(n=1, p='Headphone'): return F('out', AN, '1/4" TRS', n, p)

def flat(ports):
    out = []
    for p in ports: out.extend(flat(p) if isinstance(p, list) else [p])
    return out

class Book:
    """Collects models by file, checks them and writes the brand files."""
    def __init__(self): self.files = {}
    def brand(self, file, mfr, url, prefix):
        self.files.setdefault(file, [])
        def add(id, pn, name, fam, cat, ru, ports, notes, src=None, verified=False, w=12, full=False, u=None,
                kg=None, d=None, watts=None, dante=None, box=None, **kw):
            ps = flat(ports)
            # no source named: say so, never credit a page nobody read
            if not src:
                if verified: print('verified with no source:', prefix + id)
                src = "General product knowledge, not checked against the maker's sheet"
            if not verified and 'Check' not in notes: notes += " Check: ports and size against the maker's sheet."
            m = dict(id=prefix + id, manufacturer=mfr, partNumber=pn, name=name, family=fam, category=cat, ru=ru,
                     widthCols=w, fullDepth=full or bool(d and d >= 450), verified=verified, source=src,
                     productUrl=u or url, notes=notes, portGroups=ps)
            if watts: m['powerW'] = watts
            if kg: m['weightKg'] = kg
            if d: m['depthMm'] = d
            if dante: m['dante'] = dict(tx=dante[0], rx=dante[1])
            if box: m['boxMm'] = dict(w=box[0], h=box[1])
            m.update(kw)
            names = [f"{p['prefix']} {i + 1}" if p['count'] > 1 else p['prefix'] for p in ps for i in range(p['count'])]
            dup = {n for n in names if names.count(n) > 1}
            assert not dup, (m['id'], 'port names repeat', dup)
            self.files[file].append(m)
            return m
        return add
    def write(self):
        ids = [m['id'] for ms in self.files.values() for m in ms]
        assert len(ids) == len(set(ids)), {i for i in ids if ids.count(i) > 1}
        ix_path = os.path.join(CAT, 'index.json'); names = json.load(open(ix_path))
        other = {}
        for f in names:
            if f in self.files: continue
            d = json.load(open(os.path.join(CAT, f)))
            for m in (d if isinstance(d, list) else d.get('models', [])): other[m['id']] = f
        clash = {i: other[i] for i in ids if i in other}
        assert not clash, clash
        for f, ms in self.files.items():
            json.dump(ms, open(os.path.join(CAT, f), 'w'), indent=1)
            if f not in names: names.append(f)
        json.dump(names, open(ix_path, 'w'))
        print(sum(map(len, self.files.values())), 'models in', len(self.files), 'files:',
              ', '.join(f'{f[:-5]} {len(ms)}' for f, ms in self.files.items()))
