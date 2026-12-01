#!/usr/bin/env python3
"""Generates catalogue/dell-kvm.json: Dell rack KVM switches (Avocent-built) and Dell 1U LCD rack consoles.
Added 2026-12-01. Rear panels from Dell/Avocent user guides as remembered; counts are best guesses (verified=False)."""
import json, os
CAT = os.path.join(os.path.dirname(__file__), '..', 'catalogue')
def R(d, t, c, n, p): return dict(face='rear', dir=d, type=t, connector=c, count=n, prefix=p)
OUT = []
SRC = 'Dell KVM switch and rack console user guides (Avocent-built); port counts from the model number'
def add(id, pn, name, fam, ports, notes, url='https://www.dell.com/en-au/shop/kvm-switches/ar/8326'):
    OUT.append(dict(id='dell-' + id, manufacturer='Dell', partNumber=pn, name=name, family=fam, category='control',
                    ru=1, widthCols=12, fullDepth=False, verified=False, source=SRC, productUrl=url, notes=notes, portGroups=ports))

def kvm(ari, lan, psu, serial=True, ps2=False):
    p = [R('io', 'KVM link', 'RJ45', ari, 'ARI port (Cat 5 to SIP dongle)'),
         R('io', 'Ethernet', 'RJ45', lan, 'LAN'),
         R('out', 'Other', 'VGA', 1, 'Local console VGA'),
         R('io', 'USB', 'USB-A', 2, 'Local console USB')]
    if ps2: p.append(R('io', 'Other', 'PS/2', 2, 'Local console PS/2'))
    if serial: p.append(R('io', 'RS-232', 'DB9', 1, 'Setup (serial)'))
    p.append(R('in', 'Power', 'IEC C14', psu, 'AC In'))
    return p

CHK = ' Check: LAN count, power inlets and local console ports against your unit.'
add('dav2108', 'DAV2108', 'Digital KVM switch DAV2108, 8 ports, 1 local + 1 remote user', 'Dell Digital KVM (DAV)', kvm(8, 1, 1, serial=False),
    '1U KVM over IP switch: 8 servers through Dell SIP dongles (VGA/USB, DVI, HDMI or DisplayPort) on Cat 5, one remote user over IP and one local console (pairs with the Dell 18.5 in LED rack console). Single internal supply.' + CHK)
add('dav2216', 'DAV2216', 'Digital KVM switch DAV2216, 16 ports, 1 local + 2 remote users', 'Dell Digital KVM (DAV)', kvm(16, 1, 1, serial=False),
    '1U KVM over IP switch: 16 servers through Dell SIP dongles on Cat 5, two remote users over IP and one local console. Single internal supply.' + CHK)
add('dmpu108e', 'DMPU108E', 'Remote Console Switch DMPU108E, 8 ports, 1 local + 1 remote user', 'Dell Remote Console Switch (DMPU)', kvm(8, 1, 1),
    '1U KVM over IP switch (Avocent MergePoint Unity based): 8 ARI ports for Dell SIP / MPUIQ modules, one remote user and one local console, serial setup port.' + CHK)
add('dmpu2016', 'DMPU2016', 'Remote Console Switch DMPU2016, 16 ports, 1 local + 2 remote users', 'Dell Remote Console Switch (DMPU)', kvm(16, 2, 2),
    '1U KVM over IP switch (Avocent MergePoint Unity based): 16 ARI ports, two remote users plus a local console, dual LAN and dual power.' + CHK)
add('dmpu4032', 'DMPU4032', 'Remote Console Switch DMPU4032, 32 ports, 1 local + 4 remote users', 'Dell Remote Console Switch (DMPU)', kvm(32, 2, 2),
    '1U KVM over IP switch (Avocent MergePoint Unity based): 32 ARI ports, four remote users plus a local console, dual LAN and dual power.' + CHK)
add('2161ds-2', '2161DS-2', 'Console Switch 2161DS-2, 16 ports, 1 local + 2 remote users (legacy)', 'Dell Remote Console Switch (legacy)', kvm(16, 1, 1, ps2=True),
    'Legacy 1U KVM over IP switch: 16 ARI ports for Dell SIP dongles, two remote users and one local console (PS/2 or USB). Single supply.' + CHK)
add('4161ds', '4161DS', 'Console Switch 4161DS, 16 ports, 1 local + 4 remote users (legacy)', 'Dell Remote Console Switch (legacy)', kvm(16, 2, 2, ps2=True),
    'Legacy 1U KVM over IP switch: 16 ARI ports, four remote users and one local console, dual supply.' + CHK)
add('2160as', '2160AS', 'Console Switch 2160AS, 16 ports, 2 local users, analogue (legacy)', 'Dell Remote Console Switch (legacy)',
    [R('io', 'KVM link', 'RJ45', 16, 'ARI port (Cat 5 to SIP dongle)'),
     R('io', 'KVM link', 'RJ45', 1, 'Analog user (Cat 5 to user station)'),
     R('out', 'Other', 'VGA', 1, 'Local console VGA'), R('io', 'USB', 'USB-A', 2, 'Local console USB'),
     R('io', 'Other', 'PS/2', 2, 'Local console PS/2'), R('in', 'Power', 'IEC C14', 1, 'AC In')],
    'Legacy 1U analogue KVM switch: 16 ARI ports, one local console and one extended analogue user over Cat 5. No IP access.' + CHK)
add('dkmmled185', 'DKMMLED185-001', '18.5 in LED rack console, 1U (KMM)', 'Dell rack console',
    [R('in', 'Other', 'VGA', 1, 'Video In'), R('in', 'USB', 'USB-A', 1, 'Keyboard/mouse (USB)'), R('in', 'Power', 'IEC C14', 1, 'AC In')],
    '1U slide-out 18.5 in LED monitor, keyboard and touch pad for the local console of a Dell KVM switch, which usually sits in the U below or mounts behind the tray. Check: power inlet (some ship with an external adapter).')
add('17fp', '17FP', 'PowerEdge 17FP 17 in rack console, 1U (legacy)', 'Dell rack console',
    [R('in', 'Other', 'VGA', 1, 'Video In'), R('in', 'Other', 'PS/2', 2, 'Keyboard/mouse (PS/2)'), R('in', 'USB', 'USB-A', 1, 'Keyboard/mouse (USB)'),
     R('in', 'Power', 'IEC C14', 1, 'AC In')],
    'Legacy 1U slide-out 17 in LCD, keyboard and touch pad for a Dell KVM switch local console. Check: connectors.')
ids = [m['id'] for m in OUT]; assert len(ids) == len(set(ids))
json.dump(OUT, open(os.path.join(CAT, 'dell-kvm.json'), 'w'), indent=1); print('dell-kvm.json', len(OUT))
ip = os.path.join(CAT, 'index.json'); idx = json.load(open(ip))
if 'dell-kvm.json' not in idx: idx.append('dell-kvm.json'); json.dump(idx, open(ip, 'w'))
print(len(idx), 'files in index')
