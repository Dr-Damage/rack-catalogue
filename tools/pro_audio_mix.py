#!/usr/bin/env python3
"""Rack mixers, stage racks, console engines, wireless and in-ear systems from the big live sound makers (added 2026-12-23).

  yamaha-more.json  midas.json  klarkteknik-more.json  allenheath-range.json  digico-more.json  avid-venue.json
  ssl-more.json  soundcraft.json  behringer-more.json  presonus.json  klang.json  shure-range.json  sennheiser-range.json
The earlier files (yamaha.json, allenheath.json, shure.json, ...) keep the units they already had; nothing is repeated here.
See pro_audio_lib.py for the house rules."""
from pro_audio_lib import *
B = Book()
def slug(s):
    for x in ' ./|:&': s = s.replace(x, '-')
    return s.lower().replace('+', 'plus')

# ======================= Yamaha =======================
a = B.brand('yamaha-more.json', 'Yamaha', 'https://usa.yamaha.com/products/proaudio/', 'yam-')
YI, YC, YP, YS = ('https://usa.yamaha.com/products/proaudio/' + x for x in ('interfaces/', 'processors/', 'power_amps/', 'accessories/'))
YCAT = 'Yamaha product page and pro audio catalogue'
DP = lambda: R('io', DAN, 'etherCON', 2, 'Dante Pri/Sec')
a('rio3224-d3', 'Rio3224-D3', 'Rio3224-D3 Dante stage rack, 32 in / 16 out', 'R series', 'audio', 5,
  face('front', MIC(32), AOUT(16, 'Line Out'), AESO(4, 'AES Out')) + [PH(), DP(), LAN(1, 'Control Network', 'etherCON'), AC('IEC (V-lock)', 2)],
  'Dante stage rack with redundant power: 32 mic/line inputs, 16 line outputs, eight AES output channels on four XLRs.', YCAT, True, u=YI, kg=13.2, d=370, watts=100, dante=(32, 26))
a('rio1608-d3', 'Rio1608-D3', 'Rio1608-D3 Dante stage rack, 16 in / 8 out', 'R series', 'audio', 3,
  face('front', MIC(16), AOUT(8, 'Line Out')) + [PH(), DP(), LAN(1, 'Control Network', 'etherCON'), AC('IEC (V-lock)', 2)],
  'Dante stage rack with redundant power: 16 mic/line inputs and 8 line outputs.', YCAT, True, u=YI, kg=9.4, d=370, watts=60, dante=(16, 10))
for id, i, o, ru, dn in (('Ri8-D', 8, 0, 1, (8, 0)), ('Ro8-D', 0, 8, 1, (0, 8)), ('Rio3224-D', 32, 16, 5, (32, 24)), ('Rio1608-D', 16, 8, 3, (16, 8))):
    fr = ([MIC(i)] if i else []) + ([AOUT(o, 'Line Out')] if o else []) + ([AESO(4, 'AES Out')] if id == 'Rio3224-D' else [])
    a(id.lower(), id, f'{id} Dante stage rack' + (f', {i} in / {o} out' if i and o else f', {i} inputs' if i else f', {o} outputs'), 'R series', 'audio', ru,
      face('front', *fr) + [DP(), AC()], 'First-generation Yamaha Dante rack, discontinued but common on tour. Check: depth and weight.', None, False, u=YI, dante=dn)
a('rsio64-d', 'RSio64-D', 'RSio64-D Dante / Mini-YGDAI audio interface', 'R series', 'audio', 2,
  [R('io', OTH, 'Card slot', 4, 'Mini-YGDAI Card Slot'), DP(), WCK(), R('in', PWR, 'XLR4M', 1, '24 V DC In'), AC('IEC (V-lock)')],
  'Converts between Dante (64 x 64) and up to four Mini-YGDAI cards of 16 channels each.', YCAT, True, u=YI + 'rsio64-d/', kg=6.1, d=365, watts=60, dante=(64, 64))
a('rmio64-d', 'RMio64-D', 'RMio64-D Dante / MADI converter', 'R series', 'audio', 1,
  [DP(), COAXM(1, 1), R('in', MADI, 'SC', 1, 'MADI Optical In'), R('out', MADI, 'SC', 1, 'MADI Optical Out'), WCK(), R('in', PWR, 'XLR4M', 1, '24 V DC In'), AC('IEC (V-lock)')],
  'Converts 64 channels between Dante and MADI, both ways. Check: optical connector, size and weight.', None, False, u=YI + 'rmio64-d/', dante=(64, 64))
a('ruio0804-d', 'RUio0804-D', 'RUio0804-D Dante audio interface, 8 in / 4 out', 'RUio', 'audio', 1,
  [MIC(8), AOUT(4, 'Line Out'), DANTE(2, 'RJ45'), LAN(1, 'Control Network'), AC()], '1U Dante interface with eight mic/line inputs and four outputs. Check: XLR face.', YCAT, True, u=YI,
  kg=3.7, d=369, watts=30, dante=(8, 4))
a('ruio16flx-d', 'RUio16FLX-D', 'RUio16FLX-D Dante audio interface, 16 configurable channels', 'RUio', 'audio', 1,
  [R('io', AN, EB, 16, 'Flex In/Out'), DANTE(2, 'RJ45'), LAN(1, 'Control Network'), AC()], '1U Dante interface; each of the 16 channels can be an input or an output.', YCAT, True, u=YI, kg=4, d=369, watts=30, dante=(16, 16))
a('ruio1608sb-d', 'RUio1608SB-D', 'RUio1608SB-D Dante stage box, 16 in / 8 out', 'RUio', 'audio', 4,
  face('front', MIC(16), AOUT(8, 'Line Out')) + [DANTE(2, 'etherCON'), AC()], 'Floor stage box (374 mm wide) that rack mounts in 4U with the RK-RUio1608SB kit.', YCAT, True, u=YI,
  kg=3.5, d=145, watts=40, dante=(16, 8), box=(374, 170))
a('ruio16-d', 'RUio16-D', 'RUio16-D USB / Dante interface', 'RUio', 'audio', 1,
  [R('io', USB, 'USB-C', 1, 'USB'), DANTE(2, 'RJ45'), AIN(2, 'Line In', 'XLR/TRS combo'), AOUT(2, 'Line Out'), R('in', PWR, 'DC jack', 1, 'DC In')],
  '16 x 16 USB to Dante interface for plug-in hosting and recording. Desktop box, half rack width. Check: ports.', None, False, w=6, u=YI, dante=(16, 16))
a('tio1608-d', 'Tio1608-D', 'Tio1608-D Dante stage rack, 16 in / 8 out', 'T series', 'audio', 3, face('front', MIC(16, c='XLR/TRS combo'), AOUT(8, 'Line Out')) + [DANTE(2, 'etherCON'), AC()],
  'First-generation Dante stage rack for TF consoles. Check: depth and weight.', None, False, u=YI, dante=(16, 8))
MIDI = lambda n='MIDI': [R('in', OTH, 'MIDI DIN', 1, n + ' In'), R('out', OTH, 'MIDI DIN', 1, n + ' Out')]
a('dme7', 'DME7', 'DME7 signal processor', 'DME', 'audio', 3,
  [DP(), LAN(1, 'Network'), R('io', OTH, 'RJ45', 1, 'DCP Wall Panels'), R('in', GP, EB, 16, 'GPI'), R('out', GP, EB, 8, 'GPO'), MIDI(), R('io', USB, 'USB-C', 1, 'USB-C'), R('io', USB, 'USB-A', 1, 'USB-A'), AC('IEC (V-lock)', 2)],
  'Installed sound processor on Dante only: 64 x 64 as standard, up to 256 x 256. Redundant power.', YCAT, True, u=YC, kg=9.5, d=363, watts=100, dante=(64, 64))
for id, dn, gi, go in (('DME5', 64, 16, 8), ('DME3', 16, 8, 4)):
    a(id.lower(), id, f'{id} signal processor', 'DME', 'audio', 1,
      [MIC(8, 'Mic/Line In', EB), R('io', AN, EB, 4, 'Flex In/Out'), AOUT(4, 'Line Out', EB), DANTE(2, 'RJ45'), LAN(1, 'Network'), LAN(1, 'Isolated Ethernet'), R('in', GP, EB, gi, 'GPI'), R('out', GP, EB, go, 'GPO'),
       R('io', USB, 'USB-C', 1, 'USB-C'), AC()], f'Installed sound processor with 16 analogue channels and Dante {dn} x {dn}.', YCAT, True, u=YC, kg=4, d=359, watts=60, dante=(dn, dn))
YDIF = lambda: [R('in', OTH, 'RJ45', 1, 'YDIF In'), R('out', OTH, 'RJ45', 1, 'YDIF Out')]
for id, dn in (('MTX5-D', 16), ('MRX7-D', 64)):
    a(id.lower(), id, f'{id} matrix processor', 'MTX / MRX', 'audio', 2,
      [MIC(8, 'Mic/Line In', EB), R('in', AN, 'RCA', 4, 'Stereo In'), AOUT(8, 'Line Out', EB), YDIF(), DANTE(2, 'RJ45'), R('in', GP, EB, 16, 'GPI'), R('out', GP, EB, 8, 'GPO'), LAN(1, 'Network'),
       R('io', RS, 'DB9', 1, 'RS-232'), R('io', OTH, 'RJ45', 1, 'DCP Wall Panels'), R('io', OTH, 'Card slot', 1, 'Mini-YGDAI Card Slot')] + [F('io', OTH, 'SD card', 1, 'SD Card'), AC()],
      f'Installed sound matrix processor with Dante {dn} x {dn}.', YCAT, True, u=YC, kg=6.3 if dn == 16 else 6.5, d=366, watts=65, dante=(dn, dn))
a('mtx3', 'MTX3', 'MTX3 matrix processor', 'MTX / MRX', 'audio', 1,
  [MIC(8, 'Mic/Line In', EB), R('in', AN, 'RCA', 4, 'Stereo In'), AOUT(8, 'Line Out', EB), YDIF(), R('in', GP, EB, 8, 'GPI'), R('out', GP, EB, 4, 'GPO'), LAN(1, 'Network'), R('io', RS, 'DB9', 1, 'RS-232'),
   R('io', OTH, 'RJ45', 1, 'DCP Wall Panels'), AC()], 'Installed sound matrix processor. Check: GPIO count.', YCAT, True, u=YC, kg=4.8, d=362, watts=50)
a('exi8', 'EXi8', 'EXi8 input expander', 'MTX / MRX', 'audio', 1, [MIC(8, 'Mic/Line In', EB), YDIF(), LAN(1, 'Network'), AC()], 'Eight-input expander for MTX and MRX over YDIF.', YCAT, True, u=YC, kg=4.3, d=355, watts=25)
a('exo8', 'EXo8', 'EXo8 output expander', 'MTX / MRX', 'audio', 1, [AOUT(8, 'Line Out', EB), YDIF(), LAN(1, 'Network'), AC()], 'Eight-output expander for MTX and MRX over YDIF.', YCAT, True, u=YC, kg=4.3, d=355, watts=25)
RIV = [LAN(2, 'Console Network', 'etherCON'), LAN(1, 'Network')]
for id, n, kg, w in (('DSP-RX', '120 input channels', 19, 190), ('DSP-RX-EX', '288 input channels', 20, 190)):
    a(id.lower(), id, f'{id} RIVAGE PM DSP engine', 'RIVAGE PM', 'audio', 5,
      [R('io', OTH, 'Card slot', 4, 'HY Card Slot'), R('io', OTH, 'Card slot', 2, 'Mini-YGDAI Card Slot'), R('io', GP, 'DB25', 1, 'GPI / GPO'), R('in', 'Timecode', 'XLR3F', 1, 'Timecode In'), WCK(), MIDI(),
       R('io', 'RS-422', 'DB9', 1, 'Remote RS-422'), R('out', GP, EB, 1, 'Fault Out'), LAN(2, 'Console Network', 'etherCON'), LAN(2, 'Network', 'etherCON'), AC('IEC (V-lock)', 2)],
      f'DSP engine for RIVAGE PM consoles, {n}. Audio joins on HY cards (TWINLANe or Dante). Redundant power.', YCAT, True, u='https://usa.yamaha.com/products/proaudio/mixers/', kg=kg, d=491, watts=w)
a('dsp-r10', 'DSP-R10', 'DSP-R10 RIVAGE PM10 DSP engine', 'RIVAGE PM', 'audio', 5,
  [R('io', OTH, 'Card slot', 4, 'HY Card Slot'), R('io', OTH, 'Card slot', 2, 'Mini-YGDAI Card Slot'), R('io', GP, 'DB25', 1, 'GPI / GPO'), WCK(), LAN(2, 'Console Network', 'etherCON'), LAN(1, 'Network', 'etherCON'), AC('IEC (V-lock)', 2)],
  'DSP engine for the RIVAGE PM10 console. Check: MIDI and timecode ports.', YCAT, False, u='https://usa.yamaha.com/products/proaudio/mixers/', kg=20, d=491)
for id, ru, ry, kg, w, h in (('RPio622', 10, 6, 29, 300, 455), ('RPio222', 5, 2, 19, 115, 232)):
    a(id.lower(), id, f'{id} RIVAGE PM I/O rack', 'RIVAGE PM', 'audio', ru,
      [R('io', OTH, 'Card slot', ry, 'RY Card Slot (16 ch)'), R('io', OTH, 'Card slot', 2, 'HY Card Slot'), R('io', OTH, 'Card slot', 2, 'Mini-YGDAI Card Slot'), WCK(), LAN(1, 'Network', 'etherCON'), R('out', GP, EB, 1, 'Fault Out'), AC('IEC (V-lock)', 2)],
      f'I/O rack for RIVAGE PM consoles with {ry} slots for 16-channel RY cards (mic in, line out, AES). Redundant power. Check: which face the RY cards are on.', YCAT, True,
      u='https://usa.yamaha.com/products/proaudio/mixers/', kg=kg, d=490, watts=w)
a('tf-rack', 'TF-RACK', 'TF-RACK digital mixer', 'TF', 'audio', 3,
  [MIC(16, c='XLR/TRS combo'), R('in', AN, 'RCA', 4, 'Stereo In'), AOUT(8, 'Omni Out'), AOUT(8, 'Omni Out (jack)', '1/4" TRS'), R('io', USB, 'USB-B', 1, 'USB to Host'), LAN(1, 'Network'),
   R('in', GP, '1/4" TRS', 1, 'Footswitch'), R('io', OTH, 'Card slot', 1, 'Expansion Slot (NY64-D Dante)'), F('io', USB, 'USB-A', 1, 'USB / iPad'), PH(), AC()],
  'Rack mixer, 40 inputs. Dante (64 x 64) comes on the optional NY64-D card.', YCAT, True, u='https://usa.yamaha.com/products/proaudio/mixers/tf/', kg=9.2, d=409, watts=85)
def sw(id, name, ru, ports, nt, kg, d, watts, **kw): a(id.lower().replace('/', '-'), id, f'{id} {name}', 'Network switches', 'network', ru, ports, nt, YCAT, True, u=YS, kg=kg, d=d, watts=watts, **kw)
sw('SWP2-10MMF', 'Dante-ready L2 switch, 10 GbE fibre', 1, [F('io', ETH, 'etherCON', 4, 'LAN (front)'), R('io', ETH, 'etherCON', 6, 'LAN (rear)'), F('io', FIB, 'opticalCON DUO', 2, 'Fibre 10G'), R('in', PWR, 'XLR4M', 1, '12 V DC In'), AC('IEC (V-lock)')],
   'Live sound switch: ten etherCON and two multimode 10 Gb opticalCON ports. The -10SMF version is single mode. Check: which face each port is on.', 4.5, 362, 21)
sw('SWP2-10SMF', 'Dante-ready L2 switch, 10 GbE single-mode fibre', 1, [F('io', ETH, 'etherCON', 4, 'LAN (front)'), R('io', ETH, 'etherCON', 6, 'LAN (rear)'), F('io', FIB, 'opticalCON DUO', 2, 'Fibre 10G'), R('in', PWR, 'XLR4M', 1, '12 V DC In'), AC('IEC (V-lock)')],
   'Live sound switch: ten etherCON and two single-mode 10 Gb opticalCON ports. Check: which face each port is on.', 4.5, 362, 21)
sw('SWP1-16MMF', 'Dante-ready L2 switch', 1, [F('io', ETH, 'etherCON', 4, 'LAN (front)'), R('io', ETH, 'etherCON', 8, 'LAN (rear)'), R('io', ETH, 'RJ45', 4, 'LAN RJ45'), F('io', FIB, 'opticalCON DUO', 1, 'Fibre'), R('in', PWR, 'XLR4M', 1, '12 V DC In'), AC('IEC (V-lock)')],
   'Live sound switch: 12 etherCON, four RJ45 and one multimode opticalCON port.', 4.6, 362, 16)
sw('SWP1-8MMF', 'Dante-ready L2 switch', 1, [F('io', ETH, 'etherCON', 4, 'LAN (front)'), R('io', ETH, 'etherCON', 4, 'LAN (rear)'), F('io', FIB, 'opticalCON DUO', 1, 'Fibre'), R('in', PWR, 'XLR4M', 1, '12 V DC In'), AC('IEC (V-lock)')],
   'Live sound switch: eight etherCON and one multimode opticalCON port.', 4.2, 362, 11)
sw('SWP1-8', 'Dante-ready L2 switch', 1, [F('io', ETH, 'etherCON', 4, 'LAN (front)'), R('io', ETH, 'etherCON', 4, 'LAN (rear)'), R('in', PWR, 'XLR4M', 1, '12 V DC In'), AC('IEC (V-lock)')], 'Live sound switch: eight etherCON ports.', 4.2, 362, 11)
sw('SWR2311P-10G', 'PoE+ L2 switch', 1, [F('io', ETH, 'RJ45', 8, 'LAN PoE+'), F('io', SFP, 'SFP / RJ45 combo', 2, 'Uplink'), AC()], 'Eight PoE+ ports and two combo uplinks, half rack width.', 2.3, 294, 280, w=6)
sw('SWR2310-28GT', 'L2 switch', 1, [F('io', ETH, 'RJ45', 24, 'LAN'), F('io', SFP, 'SFP+', 4, 'SFP+'), AC()], '24 ports and four SFP+ uplinks.', 3.9, 300, None)
sw('SWR2310-18GT', 'L2 switch', 1, [F('io', ETH, 'RJ45', 16, 'LAN'), F('io', SFP, 'SFP+', 2, 'SFP+'), AC()], '16 ports and two SFP+ uplinks; 330 mm wide, rack ears fitted.', 2.1, 200, None, box=(330, 43.5))
sw('SWR2310-10G', 'L2 switch', 1, [F('io', ETH, 'RJ45', 8, 'LAN'), F('io', SFP, 'SFP', 2, 'SFP'), AC()], 'Eight ports and two SFP uplinks, half rack width.', 1.7, 250, None, w=6)
sw('SWR2100P-10G', 'PoE L2 switch', 1, [F('io', ETH, 'RJ45', 8, 'LAN PoE+'), F('io', SFP, 'SFP', 2, 'SFP'), AC()], 'Eight PoE+ ports and two SFP uplinks, half rack width. Check: uplink type.', 1.8, 252, None, w=6)
for id, kg in (('PX10', 7.4), ('PX8', 7.2), ('PX5', 6.9), ('PX3', 6.9)):
    a(id.lower(), id, f'{id} 2-channel amplifier', 'PX', 'audio', 2, [SPK(2), SPK(2, 'Speaker Out (binding post)', 'Binding post'), SPK(2, 'Speaker Out (jack)', '1/4" TS'), AIN(2), AIN(2, 'Jack In', '1/4" TRS'), F('io', USB, 'USB-A', 1, 'USB'), AC()],
      'Two-channel PA amplifier with processing.', YCAT, True, u=YP, kg=kg, d=388)
for id, kg, i, o in (('PC412-D', 16, 1, 1), ('PC412-DI', 16, 0, 0), ('PC406-D', 15.6, 1, 1), ('PC406-DI', 15.9, 0, 0)):
    a(id.lower(), id, f'{id} 4-channel Dante amplifier' + (' (install version)' if not i else ''), 'PC', 'audio', 2,
      [SPK(4) if o else SPK(4, 'Speaker Out', EB), AIN(4) if i else AIN(4, 'Analogue In', EB), R('io', DAN, 'etherCON' if i else 'RJ45', 2, 'Dante Pri/Sec'), LAN(1, 'Control', 'etherCON' if i else 'RJ45'), AC('powerCON 32 A')],
      'Four-channel amplifier with processing and Dante. Check: mains inlet and Dante channel count.', YCAT, True, u=YP, kg=kg, d=528, dante=(4, 16))
for id, ch, kg in (('XMV4140', 4, 8.1), ('XMV4280', 4, 8.1), ('XMV8140', 8, 10.1), ('XMV8280', 8, 10.1)):
    for dd in (0, 1):
        a(id.lower() + ('-d' if dd else ''), id + ('-D' if dd else ''), f'{id}{"-D" if dd else ""} {ch}-channel amplifier' + (' with Dante' if dd else ''), 'XMV', 'audio', 2,
          [SPK(ch, 'Speaker Out', 'Barrier strip'), AIN(ch, 'Analogue In', EB)] + ([DANTE(2, 'RJ45')] if dd else [YDIF()]) + [LAN(1, 'Network'), AC('IEC C14' if ch == 4 else 'IEC C20')],
          f'{ch}-channel installation amplifier, {"Dante" if dd else "YDIF"} input. Check: mains inlet.', YCAT, True, u=YP, kg=kg, d=422, dante=(0, ch) if dd else None)
for id, ch, ru, kg in (('XMS06s4', 4, 1, 6.8), ('XMS12s4', 4, 1, 6.8), ('XMS12s8', 8, 2, 10.4), ('XMS24s8', 8, 2, 10.4)):
    for dd in ((0, 1) if ch == 8 else (0,)):
        a(id.lower() + ('-d' if dd else ''), id + ('-D' if dd else ''), f'{id}{"-D" if dd else ""} {ch}-channel amplifier' + (' with Dante' if dd else ''), 'XMS', 'audio', ru,
          [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB)] + ([DANTE(2, 'RJ45')] if dd else []) + [LAN(1, 'Network'), AC()], f'{ch}-channel installation amplifier with processing. Check: depth and mains inlet.', YCAT, False,
          u=YP, kg=kg, d=444, dante=(0, ch) if dd else None)
for id, n, kg, w, d, box in (('MA2120', 'mixer amplifier, 2 x 120 W', 4.9, 12, 379, None), ('PA2120', '2-channel amplifier, 2 x 120 W', 4.8, 12, 379, None), ('MA2030a', 'mixer amplifier, 2 x 30 W', 1.8, 6, 288, (215, 54)), ('PA2030a', '2-channel amplifier, 2 x 30 W', 1.8, 6, 288, (215, 54))):
    ma = id.startswith('MA')
    a(id.lower(), id, f'{id} {n}', 'MA / PA', 'audio', 1, [SPK(2, 'Speaker Out', EB), AIN(2, 'Mic/Line In', EB) if ma else AIN(2, 'Line In', EB)] + ([AIN(6, 'Stereo Line In (L/R)', 'RCA')] if ma else [AIN(2, 'RCA In', 'RCA')]) + [AC()],
      'Small installation amplifier.' + (' Half rack width; rack mounting needs a kit.' if w == 6 else '') + ' Check: ports.', YCAT, False, w=w, u=YP, kg=kg, d=d, box=box)

# ======================= Midas =======================
a = B.brand('midas.json', 'Midas', 'https://www.midasconsoles.com/', 'midas-')
A50 = lambda n=2, p='AES50': R('io', AES50, 'etherCON', n, p)
MID3 = [R('in', OTH, 'MIDI DIN', 1, 'MIDI In'), R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), R('out', OTH, 'MIDI DIN', 1, 'MIDI Thru')]
fr = lambda *p: face('front', *p)
for id, i, o in (('DL251', 48, 16), ('DL252', 16, 48)):
    a(id.lower(), id, f'{id} AES50 stage box, {i} in / {o} out', 'DL250 series', 'audio', 5, fr(MIC(i), AOUT(o, 'Line Out')) + [A50(3), LAN(1, 'Control', 'etherCON'), MID3, AC(n=2)],
      f'{i} Midas mic inputs and {o} line outputs, 96 kHz over AES50, dual power supplies.', f'Midas {id} data sheet', True, kg=10, d=221, watts=110)
a('dl231', 'DL231', 'DL231 AES50 stage box, 24 dual-preamp in / 24 out', 'DL200 series', 'audio', 5, fr(MIC(24), AOUT(24, 'Line Out')) + [A50(4, 'AES50 (A X/Y, B X/Y)'), MID3, AC(n=2)],
  'Each input feeds two independent preamps, so two consoles can share one stage box. Check: power inlets.', 'Midas DL231 data sheet', True, kg=15, d=410)
a('dl155', 'DL155', 'DL155 AES50 I/O rack', 'DL150 series', 'audio', 2, [MIC(8), AOUT(8, 'Line Out'), AESI(4), AESO(4), A50(), LAN(1, 'Control', 'etherCON'), R('io', RS, 'DB9', 1, 'Diagnostics'), AC()],
  'Eight mic inputs, eight line outputs and eight AES3 connectors. Check: split of the eight AES connectors.', 'Midas DL155 data sheet', True, kg=5, d=380)
for id, i, o in (('DL151', 24, 0), ('DL152', 0, 24), ('DL153', 16, 8), ('DL154', 8, 16)):
    a(id.lower(), id, f'{id} AES50 I/O rack' + (f', {i} in' if i else '') + (f', {o} out' if o else ''), 'DL150 series', 'audio', 2, ([MIC(i)] if i else []) + ([AOUT(o, 'Line Out')] if o else []) + [A50(), LAN(1, 'Control', 'etherCON'), AC()],
      'Fixed 24-channel stage box on AES50. Check: ports and weight taken from the DL155.', None, False, d=380)
a('dl32', 'DL32', 'DL32 AES50 stage box, 32 in / 16 out', 'DL series', 'audio', 3, fr(MIC(32), AOUT(16, 'Line Out')) + [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), R('out', AES, 'TOSLINK', 2, 'ADAT Out'), AESO(2), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'),
  R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), R('io', USB, 'USB-B', 1, 'USB'), PH(), AC()], '32 Midas mic inputs and 16 outputs on AES50, for M32 and X32 consoles.', 'Midas DL32 user manual', True)
a('dl16', 'DL16', 'DL16 AES50 stage box, 16 in / 8 out', 'DL series', 'audio', 2, fr(MIC(16), AOUT(8, 'Line Out')) + [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), R('out', AES, 'TOSLINK', 2, 'ADAT Out'), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'),
  R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), R('io', USB, 'USB-B', 1, 'USB'), PH(), AC()], '16 Midas mic inputs and eight outputs on AES50, for M32 and X32 consoles.', 'Midas DL16 user manual', True)
a('dl351', 'DL351', 'DL351 modular I/O rack (64 in / 64 out)', 'DL modular', 'audio', 7, [R('io', OTH, 'Card slot', 8, 'I/O Module Slot'), A50(4), LAN(1, 'Control', 'etherCON'), MID3, R('io', GP, 'DB25', 2, 'GPIO'), AC(n=2)],
  'Modular stage rack with eight slots of eight channels (mic, line, AES, D-sub).', 'Midas DL351 user manual', True, kg=16.9, d=310)
a('dl451', 'DL451', 'DL451 modular I/O rack (24 in / 24 out)', 'DL modular', 'audio', 3, [R('io', OTH, 'Card slot', 3, 'I/O Module Slot'), A50(), LAN(1, 'Control', 'etherCON'), AC(n=2)],
  'Modular stage rack with three slots of eight channels. Check: ports.', None, False)
a('dl431', 'DL431', 'DL431 24-way mic splitter', 'DL modular', 'audio', 5, fr(MIC(24)) + [AOUT(24, 'Split Out A'), AOUT(24, 'Split Out B'), A50(6), LAN(1, 'Control', 'etherCON'), AC(n=2)],
  '24-channel mic splitter with two independent digital splits and analogue splits. Check: every port.', None, False)
a('dl371', 'DL371', 'DL371 DSP engine (PRO series)', 'PRO series', 'audio', 7, [A50(8), R('io', OTH, 'etherCON', 2, 'HyperMAC Copper'), R('io', FIB, 'opticalCON DUO', 2, 'HyperMAC Fibre'), LAN(1, 'Ethernet Tunnel', 'etherCON'), WCK(), AESI(1, 'AES Sync In'),
  AESO(1, 'AES Sync Out'), AC(n=3)], 'Mix engine for PRO3, PRO6, PRO9 and PRO X consoles, with three power supplies.', 'Midas DL371 user manual', True, kg=26.7, d=310, watts=159)
a('m32r', 'M32R LIVE', 'M32R LIVE digital console (rackable)', 'M32', 'audio', 9, [MIC(16), AOUT(8, 'Line Out'), AIN(6, 'Aux In', '1/4" TRS'), AOUT(6, 'Aux Out', '1/4" TRS'), A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), AESO(1), LAN(1, 'Remote'), R('io', OTH, 'Card slot', 1, 'Expansion Slot'),
  R('io', USB, 'USB-A', 1, 'USB'), AC()], 'Compact console that can stand in a rack on its rear ears. Check: rack height and ports.', None, False)
a('m32c', 'M32C', 'M32C digital rack mixer', 'M32', 'audio', 1, [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), LAN(1, 'Remote'), R('io', OTH, 'Card slot', 1, 'Expansion Slot (USB, Dante, MADI)'), AIN(2, 'Aux In', '1/4" TRS'), AOUT(2, 'Aux Out', '1/4" TRS'),
  R('in', OTH, 'MIDI DIN', 1, 'MIDI In'), R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), F('io', USB, 'USB-A', 1, 'USB'), PH(), AC()], '40-input mix engine with no local mic inputs; stage boxes join on AES50. Check: aux connectors.', None, False)

# ======================= Klark Teknik =======================
a = B.brand('klarkteknik-more.json', 'Klark Teknik', 'https://www.klarkteknik.com/', 'kt-')
for id, nm, i, o in (('DN370', 'DN370 stereo 31-band graphic equaliser', 2, 2), ('DN371', 'DN371 stereo 31-band graphic equaliser', 2, 2), ('DN410', 'DN410 dual 5-band parametric equaliser', 2, 2), ('DN500 PLUS', 'DN500 PLUS dual compressor / expander', 2, 2)):
    a(slug(id), id, nm, 'Outboard', 'audio', 3 if id in ('DN370',) else 2 if id == 'DN371' else 1, [AIN(i), AOUT(o), AC()], 'Analogue outboard. Check: rack height and ports.', None, False)
a('dn9331', 'DN9331', 'DN9331 Helix remote controller', 'Helix', 'audio', 3, [LAN(1, 'Network'), R('io', OTH, 'XLR', 2, 'Helix Remote'), AC()], 'Hardware controller for Helix equalisers. Check: ports.', None, False)
a('dn9340e', 'DN9340E', 'DN9340E Helix dual equaliser', 'Helix', 'audio', 2, [AIN(2), AOUT(2), AESI(1), AESO(1), LAN(1), AC()], 'Dual-channel digital equaliser. Check: ports.', None, False)

# ======================= Allen & Heath =======================
a = B.brand('allenheath-range.json', 'Allen & Heath', 'https://www.allen-heath.com/hardware/', 'ah-')
AU = 'https://www.allen-heath.com/hardware/'
a('sq-rack', 'SQ-Rack', 'SQ-Rack digital rack mixer', 'SQ', 'audio', 4, fr(MIC(16), R('in', AN, '1/4" TRS', 4, 'Stereo In ST1/ST2 (L/R)'), R('in', AN, '3.5mm TRS', 1, 'Stereo In ST3'), AOUT(12, 'Line Out'), AOUT(2, 'Line Out (jack)', '1/4" TRS'), AESO(1),
  R('in', AN, 'XLR3F', 1, 'Talkback'), R('io', ETH, 'etherCON', 1, 'SLink'), R('io', OTH, 'Card slot', 1, 'I/O Port (Dante, Waves, MADI card)'), R('io', USB, 'USB-A', 1, 'USB-A'), R('io', USB, 'USB-B', 1, 'USB-B'), LAN(1), R('in', GP, '1/4" TRS', 1, 'Footswitch'),
  R('out', AN, '1/4" TRS', 1, 'Headphone')) + [AC()], '48-channel 96 kHz mixer in a rack box. Stage boxes join on SLink. Dante comes on an optional card.', 'Allen & Heath SQ-Rack data sheet', True, u=AU + 'sq/', kg=5.8, d=173, watts=75)
a('cq-18t', 'CQ-18T', 'CQ-18T digital mixer', 'CQ', 'audio', 6, fr(MIC(8), MIC(8, 'Mic/Line In (combo)', 'XLR/TRS combo'), R('in', AN, '1/4" TRS', 2, 'Stereo In (L/R)'), AOUT(2, 'Main Out'), AOUT(6, 'Line Out', '1/4" TRS'), R('out', AN, '1/4" TRS', 2, 'Headphone'),
  R('io', USB, 'USB-A', 1, 'USB-A'), R('io', USB, 'USB-B', 1, 'USB-B'), LAN(1), R('in', GP, '1/4" TRS', 1, 'Footswitch'), R('in', PWR, 'DC jack', 1, '12 V DC In')), 'Touchscreen mixer, 346 mm wide; rack mounts with an optional kit. Check: rack height with the kit.',
  'Allen & Heath CQ data sheet', True, u=AU + 'cq/', kg=3, d=89, watts=35, box=(346, 242))
a('cq-12t', 'CQ-12T', 'CQ-12T digital mixer', 'CQ', 'audio', 6, fr(MIC(5), MIC(5, 'Mic/Line In (combo)', 'XLR/TRS combo'), R('in', AN, '1/4" TRS', 2, 'Stereo In (L/R)'), AOUT(2, 'Main Out'), AOUT(6, 'Line Out', '1/4" TRS'), R('out', AN, '1/4" TRS', 1, 'Headphone'),
  R('io', USB, 'USB-A', 1, 'USB-A'), R('io', USB, 'USB-B', 1, 'USB-B'), LAN(1), R('in', PWR, 'DC jack', 1, '12 V DC In')), 'Touchscreen mixer; rack mounts with an optional kit. Check: rack height with the kit.', 'Allen & Heath CQ data sheet', False, u=AU + 'cq/')
a('cq-20b', 'CQ-20B', 'CQ-20B digital rack mixer', 'CQ', 'audio', 3, fr(MIC(8), MIC(6, 'Mic/Line In (combo)', 'XLR/TRS combo'), R('in', AN, '1/4" TRS', 2, 'Hi-Z In'), R('in', AN, '1/4" TRS', 2, 'Stereo In (L/R)'), AOUT(2, 'Main Out'), AOUT(6, 'Line Out'),
  AOUT(2, 'Alt Out', '1/4" TRS'), R('out', AN, '1/4" TRS', 1, 'Headphone'), R('io', USB, 'USB-A', 1, 'USB-A'), R('io', USB, 'USB-B', 1, 'USB-B'), LAN(1), AC()), 'Screenless mixer run from an app; rack mounts with an optional kit. Check: rack height with the kit.',
  'Allen & Heath CQ data sheet', True, u=AU + 'cq/')
a('qu-sb', 'Qu-SB', 'Qu-SB digital rack mixer', 'Qu', 'audio', 4, fr(MIC(16, c='XLR/TRS combo'), R('in', AN, '1/4" TRS', 2, 'Stereo In (L/R)'), AOUT(12, 'Line Out'), AOUT(2, 'Matrix Out', '1/4" TRS'), R('out', AN, '1/4" TRS', 1, 'Headphone'), R('io', USB, 'USB-A', 1, 'USB-A'),
  R('io', USB, 'USB-B', 1, 'USB-B'), LAN(1), R('io', ETH, 'etherCON', 1, 'dSNAKE')) + [AC()], 'Portable 18-in 14-out rack mixer with a dSNAKE port for stage boxes. Check: XLR output count.', 'Allen & Heath Qu-SB data sheet', True, u=AU, kg=5.7, watts=55)
a('ar84', 'AR84', 'AR84 dSNAKE expander, 8 in / 4 out', 'dSNAKE', 'audio', 1, fr(MIC(8), AOUT(4, 'Line Out'), R('io', ETH, 'etherCON', 1, 'dSNAKE'), R('io', ETH, 'etherCON', 1, 'Expander')) + [AC()], 'Stage box for GLD, Qu and SQ. Check: which face the XLRs are on.',
  'Allen & Heath AR84 data sheet', True, u=AU, watts=20)
for id, i, o, ru in (('iDR-16', 16, 8, 3), ('iDR-32', 32, 16, 6), ('iDR-48', 48, 24, 8), ('iDR-64', 64, 32, 9)):
    a(id.lower(), id, f'{id} MixRack, {i} in / {o} out', 'iLive', 'audio', ru, fr(MIC(i), AOUT(o, 'Line Out'), R('io', ETH, 'RJ45', 3, 'Network'), R('io', OTH, 'RJ45', 1, 'ACE (Port A)'), R('io', OTH, 'RJ45', 1, 'PL-Anet'), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'),
      R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), R('io', OTH, 'Card slot', 1, 'Port B Card (Dante, MADI, ACE)'), R('out', AN, '1/4" TRS', 1, 'Headphone')) + [R('in', PWR, 'Locking DC', 1, 'Backup DC In'), AC()],
      'MixRack for iLive consoles, still common in churches and theatres. Check: depth and weight.', 'Allen & Heath iDR getting started guide', True, u=AU)

# ======================= DiGiCo =======================
a = B.brand('digico-more.json', 'DiGiCo', 'https://digico.biz/interfaces/', 'digico-')
DG = 'https://digico.biz/interfaces/'
a('dq-rack', 'DQ-Rack', 'DQ-Rack Dante stage rack, 48 in / 24 out', 'Stage racks', 'audio', 6, fr(MIC(48), AOUT(20, 'Line Out'), R('out', AN, 'XLR3M', 4, 'Line / AES Out')) + [R('io', DAN, 'etherCON', 2, 'Dante Pri/Sec'), R('io', USB, 'USB-B', 1, 'USB'), AC(n=2)],
  'Dante stage rack for Quantum and SD consoles, dual power supplies. The last four outputs can be AES or line. Check: Dante channel count.', 'DiGiCo DQ-Rack product page', True, u=DG, kg=11, d=266, dante=(48, 24))
a('mq-rack', 'MQ-Rack', 'MQ-Rack MADI stage rack, 48 in / 24 out', 'Stage racks', 'audio', 6, fr(MIC(48), AOUT(20, 'Line Out'), R('out', AN, 'XLR3M', 4, 'Line / AES Out')) + [COAXM(2, 2), R('io', USB, 'USB-B', 1, 'USB'), AC(n=2)],
  'MADI version of the DQ-Rack. Check: MADI connector count, size and weight taken from the DQ-Rack.', None, False, u=DG, kg=11, d=266)
a('a168-stage', 'A168 STAGE', 'A168 STAGE remote I/O, 16 in / 8 out', '4REA4', 'audio', 4, fr(MIC(16), AOUT(8, 'Line Out')) + [R('io', OTH, 'RJ45', 2, 'A3232 Link'), AC()], 'Stage box for the 4REA4 processor and S-series consoles; needs the 19-inch rack kit. Sockets for A3232 and mains are on the side.',
  'DiGiCo A168 STAGE data sheet', True, u=DG, kg=7, d=194, watts=35, box=(421.4, 183))
a('a168d-stage', 'A168D STAGE', 'A168D STAGE Dante remote I/O, 16 in / 8 out', '4REA4', 'audio', 4, fr(MIC(16), AOUT(8, 'Line Out')) + [DANTE(2, 'RJ45'), AC()], 'Dante version of the A168 STAGE. Check: size and weight taken from the A168 STAGE.', None, False, u=DG,
  kg=7, d=194, box=(421.4, 183), dante=(16, 8))
a('orange-box', 'Orange Box', 'Orange Box format converter', 'Converters', 'audio', 2, [R('io', OTH, 'Card slot', 2, 'DMI Card Slot A/B'), AC(n=2)], 'Two DMI cards in one box turn one audio format into another, such as MADI to Dante. Dual power supplies.', 'DiGiCo Orange Box product page', True, u=DG + 'orange-box')
a('little-red-box', 'Little Red Box', 'Little Red Box MADI coax / fibre converter', 'Converters', 'audio', 1, [COAXM(2, 2), R('io', FIB, 'LC duplex', 2, 'Fibre'), AC(n=2)], 'Splits and converts MADI. Check: every port.', None, False, u=DG)
a('purple-box', 'Purple Box', 'Purple Box MADI coax / Optocore fibre converter', 'Converters', 'audio', 1, [COAXM(2, 2), R('io', FIB, 'opticalCON DUO', 2, 'Optocore Fibre'), WCK(), AC(n=2)], 'Carries MADI over an Optocore fibre loop. Check: every port.', None, False, u=DG)

# ======================= Avid VENUE =======================
a = B.brand('avid-venue.json', 'Avid', 'https://www.avid.com/products/venue-s6l', 'avid-')
AVA = lambda: LAN(2, 'AVB Ethernet (A/B)', 'etherCON')
for id, dsp in (('E6L-112', 2), ('E6L-144', 2), ('E6L-192', 4)):
    a(id.lower(), id, f'{id} VENUE S6L engine', 'VENUE S6L', 'audio', 5, [AVA(), R('io', FIB, 'opticalCON DUO', 2, 'AVB Fibre'), WCK(), R('io', USB, 'USB-A', 4, 'USB'), AC('IEC C14', 2)],
      f'Mix engine for VENUE S6L consoles, {id[-3:]} channels. Check: AVB socket count, USB count and power supplies.', 'Avid VENUE S6L architect specification', True, kg=33.5, d=537)
a('stage-64', 'Stage 64', 'VENUE Stage 64 I/O rack', 'VENUE S6L', 'audio', 10, [R('io', OTH, 'Card slot', 8, 'I/O Card Slot (8 ch)'), COAXM(2, 2), AVA(), R('io', FIB, 'opticalCON DUO', 1, 'AVB Fibre'), WCK(), AC('IEC C14', 2)],
  'Modular stage rack for S6L: eight slots of eight channels, sold as 48 in and 8 out, plus 64 MADI outputs. Weighs up to 31.2 kg when full. Check: MADI connectors.', 'Avid VENUE S6L architect specification', True, kg=20.8, d=310)
a('stage-48', 'Stage 48', 'VENUE Stage 48 I/O rack', 'VENUE S6L', 'audio', 5, fr(MIC(48), AOUT(16, 'Line Out')) + [AVA(), AC('IEC C14', 2)], 'Fixed stage rack for S6L. Check: rack height, outputs and ports.', None, False)
a('stage-32', 'Stage 32', 'VENUE Stage 32 I/O rack', 'VENUE S6L', 'audio', 5, [R('io', OTH, 'Card slot', 4, 'I/O Card Slot (8 ch)'), AVA(), R('io', FIB, 'opticalCON DUO', 1, 'AVB Fibre'), WCK(), AC('IEC C14', 2)], 'Modular stage rack for S6L with four slots, sold as 24 in and 8 out.', 'Avid VENUE S6L architect specification', True, kg=22)
a('stage-16', 'Stage 16', 'VENUE Stage 16 I/O rack', 'VENUE S6L', 'audio', 4, fr(MIC(16), AOUT(8, 'Line Out'), AESO(2)) + [AVA(), AC()], 'Fixed stage rack for S6L: 16 mic in, 8 line out and two AES outputs. AVB is copper only.', 'Avid VENUE S6L architect specification', True, kg=9.5)
a('local-16', 'Local 16', 'VENUE Local 16 I/O rack', 'VENUE S6L', 'audio', 3, [MIC(8), AOUT(8, 'Line Out'), AESI(4), AESO(4), AVA(), R('io', FIB, 'opticalCON DUO', 1, 'AVB Fibre'), AC()], 'Local rack for S6L: eight analogue and four AES in and out.', 'Avid VENUE S6L architect specification', True, kg=9.5)

# ======================= Solid State Logic =======================
a = B.brand('ssl-more.json', 'Solid State Logic', 'https://solidstatelogic.com/', 'ssl-')
SSLU = 'https://solidstatelogic.com/products/dante-live-sound'
DS4 = lambda: [R('io', DAN, 'etherCON', 2, 'Dante Pri/Sec'), R('io', SFP, 'SFP', 2, 'Dante SFP Pri/Sec')]
SG = 'SSL A16.D16, A32, D64 and GPIO 32 user guide'
NIO = lambda: [F('io', DAN, 'etherCON', 2, 'Dante Pri/Sec'), AC('IEC C14', 2)]
DB = lambda d, t, n, p, c='DB25': R(d, t, c, n, p)
NW = ' Redundant power and Dante at 48 or 96 kHz. Check: Dante socket type.'
a('a16-d16', 'A16.D16', 'A16.D16 Dante analogue and AES I/O', 'Network I/O', 'audio', 2, [MIC(4), DB('in', AN, 2, 'Line In (8 ch each)'), DB('out', AN, 2, 'Line Out (8 ch each)'), DB('io', AES, 1, 'AES3 In/Out 1-16'), DB('io', GP, 1, 'GPIO')] + NIO(),
  '16 analogue and 16 AES channels each way (four of the inputs take mics).' + NW + ' Check: D-sub count and how the mic inputs are wired.', SG, True, u=SSLU, kg=9.5, d=460, watts=100, dante=(32, 32))
a('a32', 'A32', 'A32 Dante analogue I/O', 'Network I/O', 'audio', 2, [DB('in', AN, 4, 'Line In (8 ch each)'), DB('out', AN, 4, 'Line Out (8 ch each)')] + NIO(), '32 analogue line channels each way.' + NW, SG, True, u=SSLU, kg=9.5, d=460, watts=100, dante=(32, 32))
a('d64', 'D64', 'D64 Dante AES I/O', 'Network I/O', 'audio', 2, [DB('io', AES, 8, 'AES3 In/Out (8 ch each)')] + NIO(), '64 AES channels each way (32 AES3 pairs).' + NW, SG, True, u=SSLU, kg=9.5, d=460, watts=100, dante=(64, 64))
a('gpio-32', 'GPIO 32', 'GPIO 32 network GPIO', 'Network I/O', 'audio', 2, [DB('io', GP, 8, 'GPIO (4 in / 4 out each)')] + NIO(), '32 inputs and 32 relay outputs, controlled over the audio network.' + NW, SG, True, u=SSLU, kg=9.5, d=460, watts=100)
a('d-32-32', 'D 32.32', 'D 32.32 MADI AES stage box', 'Live MADI I/O', 'audio', 2, [F('in', AES, 'XLR3F', 16, 'AES In'), F('out', AES, 'XLR3M', 16, 'AES Out'), F('io', FIB, 'opticalCON DUO', 2, 'Blacklight II'), COAXM(8, 8), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'), R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), DB('io', GP, 1, 'GPIO'), AC('IEC C14', 2)],
  '32 AES channels each way for SSL Live consoles, with the Blacklight II fibre concentrator built in. Check: split of the XLRs, MIDI and GPIO connectors.', None, False, u='https://solidstatelogic.com/products/madi')
for id, i, o, ru in (('ML 32.32', 32, 32, 5), ('ML 32.32 Split', 32, 32, 5), ('ML 12.12', 12, 12, 3)):
    a(slug(id), id, f'{id} MADI stage box, {i} in / {o} out', 'Live MADI I/O', 'audio', ru, fr(MIC(i), AOUT(o, 'Line Out')) + ([AOUT(32, 'Mic Split Out')] if 'Split' in id else []) + [COAXM(2, 2), WCK(), DB('io', GP, 1, 'GPIO'), AC('IEC C14', 2)], 'Stage box for SSL Live consoles on MADI, redundant links and power.' + (' This version adds 32 split mic outputs on the rear.' if 'Split' in id else '') + (' Check: rack height.' if i == 12 else ' Check: GPIO connector and second-console MADI.'), None, False,
      u='https://solidstatelogic.com/products/madi')
a('blacklight-ii', 'Blacklight II Concentrator', 'Blacklight II MADI concentrator', 'Live MADI I/O', 'audio', 1, [COAXM(8, 8), R('io', FIB, 'opticalCON DUO', 2, 'Blacklight Fibre'), WCK(), AC('IEC C14', 2)], 'Carries up to 256 channels of MADI each way on one fibre cable. Check: ports.', None, False, u='https://solidstatelogic.com/products/madi')
a('madi-dante-bridge', 'Network I/O MADI Bridge', 'Network I/O MADI bridge (Dante)', 'Network I/O', 'audio', 1, [COAXM(2, 2), DS4(), WCK(), AC('IEC C14', 2)], 'Converts 64 channels between MADI and Dante, with redundancy. Check: ports.', None, False, u=SSLU, dante=(64, 64))
a('alpha-link-madi-ax', 'Alpha-Link MADI AX', 'Alpha-Link MADI AX 24-channel converter', 'Alpha-Link', 'audio', 2, [R('in', AN, 'DB25', 3, 'Line In 1-8 / 9-16 / 17-24'), R('out', AN, 'DB25', 3, 'Line Out 1-8 / 9-16 / 17-24'), R('in', AES, 'TOSLINK', 3, 'ADAT In'), R('out', AES, 'TOSLINK', 3, 'ADAT Out'),
  R('in', MADI, 'SC', 1, 'MADI Optical In'), R('out', MADI, 'SC', 1, 'MADI Optical Out'), WCK(), AC()], '24 analogue channels each way to MADI and ADAT. Check: ports.', None, False)
a('the-bus-plus', 'THE BUS+', 'THE BUS+ stereo bus compressor', 'Outboard', 'audio', 2, [AIN(2), AOUT(2), AIN(2, 'Sidechain In'), AC()], 'Stereo bus compressor. Check: ports.', None, False)
a('fusion', 'Fusion', 'Fusion stereo analogue processor', 'Outboard', 'audio', 2, [AIN(2), AOUT(2), AOUT(2, 'Insert Send'), AIN(2, 'Insert Return'), AC()], 'Stereo analogue colour processor. Check: ports.', None, False)

# ======================= Soundcraft =======================
a = B.brand('soundcraft.json', 'Soundcraft', 'https://www.soundcraft.com/', 'scraft-')
for id, i, o, ru in (('Mini Stagebox 32', 32, 8, 3), ('Mini Stagebox 16', 16, 8, 2)):
    a(slug(id), id, f'{id} remote I/O, {i} in / {o} out', 'Stage boxes', 'audio', ru, fr(MIC(i), AOUT(o, 'Line Out'), *([AESO(4)] if i == 32 else [])) + [R('io', MADI, 'etherCON', 1, 'MADI (Cat5)'), AC()], 'Stage box for Si and Vi consoles over Cat5 MADI. Check: connector types and link sockets.', None, False)
a('compact-stagebox', 'Compact Stagebox 32x16', 'Compact Stagebox, 32 in / 16 out', 'Stage boxes', 'audio', 4, fr(MIC(32), AOUT(8, 'Line Out'), AESO(4)) + [R('io', OTH, 'Card slot', 2, 'Expansion Slot (D21m)'), R('io', MADI, 'etherCON', 2, 'MADI (Cat5) Main/Backup'), GPIO(1), AC()],
  'Stage box for Si and Vi consoles: 32 mic/line in, eight line out, eight channels of AES out and two expansion slots. Check: MADI sockets.', None, False)
a('vi-stagebox', 'Vi Stagebox', 'Vi Stagebox modular stage rack', 'Stage boxes', 'audio', 9, [R('io', OTH, 'Card slot', 12, 'I/O Card Slot'), R('io', MADI, 'etherCON', 2, 'MADI (Cat5) Main/Backup'), AC('IEC C14', 2)], 'Modular stage rack for Vi consoles. Check: rack height and slot count.', None, False)
a('local-rack', 'Vi Local Rack', 'Vi Local Rack', 'Stage boxes', 'audio', 9, [R('io', OTH, 'Card slot', 12, 'I/O Card Slot'), R('io', MADI, 'etherCON', 2, 'MADI (Cat5) Main/Backup'), WCK(), AC('IEC C14', 2)], 'DSP and local I/O rack for Vi consoles. Check: every port.', None, False)
a('ui24r', 'Ui24R', 'Ui24R digital rack mixer', 'Ui', 'audio', 4, fr(MIC(10, c='XLR/TRS combo'), MIC(10, 'Mic In'), R('in', AN, 'RCA', 2, 'Line In (L/R)'), AOUT(8, 'Aux Out'), AOUT(2, 'Main Out'), R('out', AN, '1/4" TRS', 2, 'Headphone'), R('io', USB, 'USB-A', 2, 'USB-A'), R('io', USB, 'USB-B', 1, 'USB-B'),
  R('out', 'HDMI', 'HDMI', 1, 'HDMI'), LAN(1), R('in', GP, '1/4" TRS', 1, 'Footswitch')) + [AC()], '24-input rack mixer run from a browser over its own Wi-Fi. Check: size.', None, False)
a('ui16', 'Ui16', 'Ui16 digital rack mixer', 'Ui', 'audio', 3, fr(MIC(8, c='XLR/TRS combo'), MIC(4, 'Mic In'), R('in', AN, 'RCA', 2, 'Line In (L/R)'), AOUT(4, 'Aux Out'), AOUT(2, 'Main Out'), R('out', AN, '1/4" TRS', 2, 'Headphone'), R('io', USB, 'USB-A', 2, 'USB-A'), LAN(1), R('in', GP, '1/4" TRS', 1, 'Footswitch')) + [AC()],
  '16-input rack mixer run from a browser over its own Wi-Fi. Check: size.', None, False)

# ======================= Behringer =======================
a = B.brand('behringer-more.json', 'Behringer', 'https://www.behringer.com/', 'beh-')
a('x32-core', 'X32 CORE', 'X32 CORE digital rack mixer', 'X32', 'audio', 1, [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), LAN(1, 'Remote'), R('io', OTH, 'Card slot', 1, 'Expansion Slot (USB, Dante, MADI)'), AIN(2, 'Aux In', '1/4" TRS'), AOUT(2, 'Aux Out', '1/4" TRS'), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'),
  R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'), F('io', USB, 'USB-A', 1, 'USB'), PH(), AC()], '40-input mix engine with no local mic inputs; stage boxes join on AES50. Check: aux connectors.', None, False)
a('sd16', 'SD16', 'SD16 stage box, 16 in / 8 out', 'S series', 'audio', 5, fr(MIC(16), AOUT(8, 'Line Out')) + [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), R('out', OTH, 'RJ45', 4, 'P16 Out'), AC()], 'Floor stage box with P16 monitor sockets. Check: rack mounting and ports.', None, False)
a('sd8', 'SD8', 'SD8 stage box, 8 in / 8 out', 'S series', 'audio', 3, fr(MIC(8), AOUT(8, 'Line Out')) + [A50(), R('out', OTH, 'etherCON', 1, 'Ultranet'), R('out', OTH, 'RJ45', 4, 'P16 Out'), AC()], 'Floor stage box with P16 monitor sockets. Check: rack mounting and ports.', None, False)
a('xr18', 'X AIR XR18', 'X AIR XR18 digital mixer', 'X AIR', 'audio', 3, fr(MIC(16, c='XLR/TRS combo'), R('in', AN, '1/4" TRS', 2, 'Line In 17-18'), AOUT(2, 'Main Out'), AOUT(6, 'Aux Out'), R('out', OTH, 'RJ45', 1, 'Ultranet'), LAN(1), R('io', USB, 'USB-B', 1, 'USB'), R('in', OTH, 'MIDI DIN', 1, 'MIDI In'), R('out', OTH, 'MIDI DIN', 1, 'MIDI Out'),
  R('out', AN, '1/4" TRS', 1, 'Headphone'), AC()), '18-input mixer run from a tablet; rack ears supplied. Check: size.', None, False)
a('ada8200', 'ADA8200', 'ADA8200 8-channel ADAT converter', 'Interfaces', 'audio', 1, [F('in', AN, 'XLR/TRS combo', 8, 'Mic/Line In'), AOUT(8, 'Line Out'), R('in', AES, 'TOSLINK', 1, 'ADAT In'), R('out', AES, 'TOSLINK', 1, 'ADAT Out'), R('in', WC, 'BNC', 1, 'Word Clock In'), AC()],
  'Eight mic preamps in and eight line outputs, to ADAT. Check: input connectors.', None, False)
a('p16-i', 'P16-I', 'P16-I 16-channel input module', 'Powerplay P16', 'audio', 1, [R('in', AN, '1/4" TRS', 16, 'Line In'), R('in', AES, 'TOSLINK', 2, 'ADAT In'), R('out', OTH, 'RJ45', 1, 'Ultranet Out'), AC()], 'Feeds P16 personal monitor mixers over Ultranet.', None, False)
a('p16-d', 'P16-D', 'P16-D 16-channel Ultranet distributor', 'Powerplay P16', 'audio', 1, [R('in', OTH, 'RJ45', 1, 'Ultranet In'), R('out', OTH, 'RJ45', 8, 'Ultranet Out'), R('out', OTH, 'RJ45', 1, 'Ultranet Thru'), AC()], 'Feeds and powers up to eight P16 personal mixers. Check: size.', None, False, w=6)
for id in ('NX1000D', 'NX3000D', 'NX4-6000', 'NX6000D'):
    ch = 4 if '4-' in id else 2
    a(id.lower(), id, f'{id} {ch}-channel amplifier', 'NX', 'audio', 2, [SPK(ch), AIN(ch), LINK(ch)] + ([F('io', USB, 'USB-B', 1, 'USB')] if id.endswith('D') else []) + [AC('IEC C14')], f'{ch}-channel lightweight PA amplifier. Check: ports.', None, False)

# ======================= PreSonus =======================
a = B.brand('presonus.json', 'PreSonus', 'https://www.presonus.com/', 'presonus-')
for id, i, o, ru, li in (('StudioLive 16R', 16, 6, 1, 0), ('StudioLive 24R', 24, 8, 2, 0), ('StudioLive 32R', 32, 16, 3, 0)):
    a(slug(id), id, f'{id} digital rack mixer', 'StudioLive Series III', 'audio', ru, (fr(MIC(i, c='XLR/TRS combo')) if ru > 1 else [MIC(i, c='XLR/TRS combo')]) + [AOUT(o, 'Flex Mix Out'), AOUT(2, 'Main Out (L/R)'), R('io', ETH, 'RJ45', 1, 'AVB'), LAN(1, 'Control'), R('io', USB, 'USB-B', 1, 'USB'), PH(), AC()],
      'Rack mixer and stage box with AVB. Check: ports and which face the inputs are on.', None, False)
for id, i, o in (('NSB 16.8', 16, 8), ('NSB 8.8', 8, 8)):
    a(slug(id), id, f'{id} AVB stage box', 'NSB', 'audio', 4 if i == 16 else 3, fr(MIC(i, c='XLR/TRS combo'), AOUT(o, 'Line Out')) + [LAN(2, 'AVB', 'etherCON'), AC()], 'AVB stage box for StudioLive Series III. Check: rack mounting and size.', None, False)
a('sw5e', 'SW5E', 'SW5E AVB switch with PoE', 'NSB', 'network', 1, [LAN(4, 'AVB PoE'), LAN(1, 'AVB Uplink'), R('in', PWR, 'DC jack', 1, 'DC In')], 'Five-port AVB switch, half rack width.', None, False, w=6)
a('digimax-d8', 'DigiMax D8', 'DigiMax D8 8-channel preamp with ADAT', 'Preamps', 'audio', 1, [F('in', AN, 'XLR/TRS combo', 8, 'Mic/Line In'), AOUT(8, 'Direct Out', '1/4" TRS'), R('out', AES, 'TOSLINK', 1, 'ADAT Out'), R('in', WC, 'BNC', 1, 'Word Clock In'), AC()], 'Eight mic preamps with ADAT output. Check: ports.', None, False)

# ======================= KLANG =======================
a = B.brand('klang.json', 'KLANG', 'https://www.klang.com/', 'klang-')
a('konductor', 'KLANG:konductor', 'KLANG:konductor immersive in-ear mixing processor', 'KLANG', 'audio', 3, [R('io', OTH, 'Card slot', 3, 'DMI Card Slot'), LAN(2, 'Control', 'etherCON'), R('io', ETH, 'etherCON', 1, 'Link'), F('io', ETH, 'RJ45', 1, 'Control (PoE)'), WCK(), R('io', USB, 'USB-A', 2, 'USB'), PH(), AC(n=2)],
  '128 inputs to 16 immersive in-ear mixes, on up to three DMI cards (MADI, Dante, Optocore). Dual power supplies.', 'KLANG:konductor data sheet', True, kg=6.3, d=268)
a('fabrik', 'KLANG:fabrik', 'KLANG:fabrik immersive in-ear mixing processor', 'KLANG', 'audio', 2, [R('io', DAN, 'etherCON', 2, 'Dante Pri/Sec'), R('in', AES, 'TOSLINK', 3, 'ADAT In'), R('out', AES, 'TOSLINK', 3, 'ADAT Out'), LAN(1, 'Control'), WCK(), AC()],
  'Discontinued 56-input immersive in-ear processor on Dante and ADAT. Check: rack height and ports.', None, False, dante=(56, 56))

# ======================= Shure =======================
a = B.brand('shure-range.json', 'Shure', 'https://www.shure.com/', 'shure-')
SU = 'https://www.shure.com/en-US/products/'
ANT = lambda c=1: [R('in', RFT, 'BNC', 2, 'Antenna In A/B')] + ([R('out', RFT, 'BNC', 2, 'Antenna Cascade A/B')] if c else [])
for id, ch, kg in (('ADTQ', 4, 4.7), ('ADTD', 2, 4.7)):
    for dc in (0, 1):
        a(id.lower() + ('-dc' if dc else ''), id + ('DC' if dc else ''), f'{id}{"DC" if dc else ""} Axient Digital PSM {"quad" if ch == 4 else "dual"} in-ear transmitter' + (' (DC power option)' if dc else ''), 'Axient Digital PSM', 'audio', 1,
          [AIN(ch * 2, 'Analogue / AES In', 'XLR/TRS combo'), R('out', RFT, 'BNC', ch, 'RF Out'), DANTE(2, 'RJ45', 'Dante Pri/Sec'), LAN(2, 'Control'), F('out', AN, '3.5mm TRS', 1, 'Monitor'), AC('IEC (V-lock)'), R('out', PWR, 'IEC C13', 1, 'AC Cascade Out')]
          + ([R('in', PWR, 'Terminal block', 1, 'DC In')] if dc else []), f'{ch}-channel digital in-ear monitor transmitter with Dante; the inputs take analogue or AES3.' + ('' if ch == 4 else ' Check: RF output count.'), 'Shure Axient Digital PSM user guide', True, u=SU + 'wireless-systems/', kg=kg + (.3 if dc and ch == 4 else .2 if dc else 0), d=385, dante=(0, ch * 2))
a('anx4', 'ANX4', 'ANX4 scalable wireless receiver, up to 24 channels', 'Axient Digital', 'audio', 1, [R('in', RFT, 'BNC', 4, 'Antenna In A-D'), DANTE(2, 'RJ45', 'Dante Pri/Sec'), LAN(2, 'Control'), PH(), AC('IEC (V-lock)')],
  'Channel licences set how many Axient Digital, ULX-D or SLX-D mics it receives. Audio leaves on Dante only. Check: Dante channel count.', 'Shure ANX4 user guide', True, u=SU + 'wireless-systems/', d=385, dante=(24, 0))
for id, dn in (('SLXD4Q+', None), ('SLXD4QDAN+', (4, 0))):
    a(slug(id), id, f'{id} quad-channel digital receiver', 'SLX-D+', 'audio', 1, [ANT(), AOUT(4, 'Audio Out'), AOUT(4, 'Audio Out (jack)', '1/4" TRS'), DANTE(2, 'RJ45', 'Dante / Network') if dn else LAN(2), R('in', PWR, 'Locking DC jack', 1, '15 V DC In')],
      'Four-channel SLX-D+ receiver' + (' with Dante.' if dn else '.'), 'Shure SLX-D+ user guide', True, u=SU + 'wireless-systems/', kg=1.75, d=152, dante=dn)
a('slxd4', 'SLXD4', 'SLXD4 single-channel digital receiver', 'SLX-D', 'audio', 1, [ANT(0), AOUT(1, 'Audio Out'), AOUT(1, 'Audio Out (jack)', '1/4" TRS'), LAN(1), R('in', PWR, 'Locking DC jack', 1, '15 V DC In')], 'Half rack width receiver; two fit side by side in 1U.', 'Shure SLX-D specification sheet', True, w=6, kg=.82, d=152, u=SU + 'wireless-systems/')
a('ulxd4', 'ULXD4', 'ULXD4 single-channel digital receiver', 'ULX-D', 'audio', 1, [ANT(0), AOUT(1, 'Audio Out'), AOUT(1, 'Audio Out (jack)', '1/4" TRS'), LAN(1), R('in', PWR, 'Locking DC jack', 1, '15 V DC In')], 'Half rack width receiver.', None, False, w=6, u=SU + 'wireless-systems/')
a('ur4dplus', 'UR4D+', 'UR4D+ dual-channel receiver', 'UHF-R', 'audio', 1, [ANT(), AOUT(2, 'Audio Out'), AOUT(2, 'Audio Out (jack)', '1/4" TRS'), LAN(2), AC()], 'Discontinued UHF-R receiver, still common in hire stock. Check: network sockets.', None, False)
a('axt400', 'AXT400', 'AXT400 dual-channel receiver', 'Axient', 'audio', 1, [ANT(), AOUT(2, 'Audio Out'), LAN(2), AC()], 'First-generation Axient receiver. Check: ports.', None, False)
a('blx4r', 'BLX4R', 'BLX4R single-channel receiver', 'BLX', 'audio', 1, [ANT(0), AOUT(1, 'Audio Out'), AOUT(1, 'Audio Out (jack)', '1/4" TRS'), R('in', PWR, 'DC jack', 1, '15 V DC In')], 'Half rack width analogue receiver, rack ears supplied.', None, False, w=6)
a('glxd4rplus', 'GLXD4R+', 'GLXD4R+ digital receiver', 'GLX-D+', 'audio', 1, [R('in', RFT, 'RP-SMA', 2, 'Antenna In A/B'), AOUT(1, 'Audio Out'), AOUT(1, 'Audio Out (jack)', '1/4" TRS'), R('io', OTH, 'RJ45', 1, 'Frequency Manager'), R('in', PWR, 'DC jack', 1, '15 V DC In')], 'Half rack width dual-band receiver. Check: ports.', None, False, w=6)
a('p3t', 'P3T', 'P3T PSM 300 in-ear transmitter', 'PSM 300', 'audio', 1, [AIN(2, 'Audio In', '1/4" TRS'), AOUT(2, 'Loop Out', '1/4" TRS'), R('out', RFT, 'BNC', 1, 'Antenna Out'), R('in', PWR, 'DC jack', 1, '15 V DC In')], 'Half rack width in-ear transmitter.', None, False, w=6)
for id, n in (('PA411', 4), ('PA421B', 4)):
    a(id.lower(), id, f'{id} in-ear antenna combiner, {n} to 1', 'PSM accessories', 'audio', 1, [R('in', RFT, 'BNC', n, 'Tx In'), R('out', RFT, 'BNC', 1, 'Antenna Out'), R('out', PWR, 'DC jack', n, 'DC Out to transmitters'), AC()], 'Joins four in-ear transmitters to one antenna and powers them. Check: ports.', None, False)
a('scm820', 'SCM820', 'SCM820 8-channel automatic mixer', 'IntelliMix', 'audio', 1, [MIC(8, 'Mic/Line In', EB), AIN(1, 'Aux In', EB), AOUT(2, 'Mix Out', EB), R('out', AN, 'DB25', 1, 'Direct Out 1-8'), R('io', GP, 'DB25', 1, 'Logic'), LAN(1), PH(), AC()], 'Eight-channel automatic mic mixer. The SCM820-DB25 puts the inputs on a DB25.', 'Shure SCM820 user guide', True, kg=5.5, d=289)
a('scm820-dan', 'SCM820-DAN', 'SCM820-DAN 8-channel automatic mixer with Dante', 'IntelliMix', 'audio', 1, [MIC(8, 'Mic/Line In', EB), AIN(1, 'Aux In', EB), AOUT(2, 'Mix Out', EB), R('out', AN, 'DB25', 1, 'Direct Out 1-8'), R('io', GP, 'DB25', 1, 'Logic'), DANTE(2, 'RJ45'), PH(), AC()],
  'Eight-channel automatic mic mixer with redundant Dante. Check: Dante channel count.', 'Shure SCM820 user guide', True, kg=5.5, d=289, dante=(18, 8))
for id, n in (('MXWANI8', 8), ('MXWANI4', 4)):
    a(id.lower(), id, f'{id} audio network interface, {n} channels', 'Microflex Wireless', 'audio', 1, [AIN(n, 'Analogue In', EB), AOUT(n, 'Analogue Out', EB), R('io', DAN, 'RJ45', 4, 'Dante / PoE'), R('io', SFP, 'SFP', 1, 'SFP'), PH(), AC()],
      f'{n} analogue in and out to Dante with a built-in PoE switch, {"full" if n == 8 else "half"} rack width. Check: ports.', None, False, w=12 if n == 8 else 6, dante=(n, n))
a('aniusb-matrix', 'ANIUSB-MATRIX', 'ANIUSB-MATRIX USB audio network interface', 'Audio network interfaces', 'audio', 1, [R('io', DAN, 'RJ45', 1, 'Dante / PoE'), R('io', USB, 'USB-B', 1, 'USB'), AIN(1, 'Analogue In', EB), AOUT(1, 'Analogue Out', EB)], 'Third rack width, PoE powered: four Dante in, two out, plus USB and one analogue in and out.', None, False, w=4, dante=(2, 4))
a('sbrc', 'SBRC', 'SBRC rack-mount battery charger', 'Chargers', 'audio', 1, [LAN(2), AC(), R('out', PWR, 'IEC C13', 1, 'AC Cascade Out')], 'Charger with four slots, each for two SB900 or SB920 batteries. Check: network sockets.', None, False)
a('dfr22', 'DFR22', 'DFR22 audio processor', 'Processors', 'audio', 1, [AIN(2), AOUT(2), R('io', RS, 'DB9', 1, 'RS-232'), AC()], 'Discontinued feedback reducer and processor. Check: ports.', None, False)

# ======================= Sennheiser =======================
a = B.brand('sennheiser-range.json', 'Sennheiser', 'https://www.sennheiser.com/', 'senn-')
a('em-9046', 'EM 9046', 'EM 9046 eight-channel digital receiver mainframe', 'Digital 9000', 'audio', 3, [R('io', OTH, 'Card slot', 8, 'Receiver Module (EM 9046 DRX)'), R('in', RFT, 'N', 2, 'Antenna In A/B'), R('out', RFT, 'N', 2, 'Antenna Cascade A/B'), AOUT(8, 'Audio Out'), R('out', AN, 'DB25', 1, 'Audio Out 1-8 (D-sub)'), WCK(), LAN(1), PH(), AC()],
  'Frame for up to eight Digital 9000 receivers. Shown with one analogue output module (AAO); a second module, analogue or AES (DAO), can be added. Check: network socket and size.', 'Sennheiser Digital 9000 manual', True)
a('em-6000', 'EM 6000', 'EM 6000 dual-channel digital receiver', 'Digital 6000', 'audio', 1, [ANT(), AOUT(2, 'Audio Out'), AOUT(2, 'Audio Out (jack)', '1/4" TRS'), R('out', AES, 'XLR3M', 1, 'AES Out'), WCK(), LAN(1), PH(), AC()],
  'Two-channel Digital 6000 receiver without Dante.', 'Sennheiser EM 6000 technical data', True, u='https://docs.cloud.sennheiser.com/en-us/digital-6000/digital-6000/specs-em6000.html', kg=5.2, d=373, watts=35)
a('l-6000', 'L 6000', 'L 6000 rack charger', 'Digital 6000', 'audio', 1, [LAN(1), AC(), F('io', OTH, 'Charging bay', 4, 'Charging Module')], 'Charges up to eight batteries in four modules (LM 6060, 6061, 6062).', 'Sennheiser L 6000 manual', True, kg=5.1, d=373, watts=85)
for id, ch in (('EM 2000', 1), ('EM 2050', 2)):
    a(slug(id), id, f'{id} {"dual" if ch == 2 else "single"}-channel receiver', '2000 series', 'audio', 1, [ANT(ch == 2), AOUT(ch, 'Audio Out'), AOUT(ch, 'Audio Out (jack)', '1/4" TRS'), LAN(1), PH(), AC()], 'Analogue UHF receiver, still common in hire stock.' + (' Half rack width.' if ch == 1 else '') + ' Check: ports.', None, False, w=6 if ch == 1 else 12)
for id in ('EM 100 G4', 'EM 300-500 G4'):
    a(slug(id), id, f'{id} receiver', 'evolution wireless G4', 'audio', 1, [ANT(0), AOUT(1, 'Audio Out'), AOUT(1, 'Audio Out (jack)', '1/4" TRS')] + ([LAN(1)] if '300' in id else [R('io', OTH, 'RJ11', 1, 'Data')]) + [R('in', PWR, 'DC jack', 1, '12 V DC In'), PH()],
      'Half rack width analogue receiver; two fit side by side in 1U with the GA 3 rack kit.', None, False, w=6)
a('ew-dx-em-2-dante', 'EW-DX EM 2 Dante', 'EW-DX EM 2 Dante dual-channel receiver', 'EW-DX', 'audio', 1, [ANT(0), AOUT(2, 'Audio Out'), AOUT(2, 'Audio Out (jack)', '1/4" TRS'), DANTE(2, 'RJ45', 'Dante / Network'), R('in', PWR, 'DC jack', 1, '12 V DC In'), PH()], 'Two-channel digital receiver with Dante, half rack width. Check: network sockets and rack height.',
  None, False, w=6, dante=(2, 0))
for id, n, dn in (('SL MCR DW 4 Dante', 4, (4, 4)), ('SL MCR DW 2 Dante', 2, (2, 2))):
    a(slug(id), id, f'{id} SpeechLine {n}-channel receiver', 'SpeechLine Digital', 'audio', 1, [AOUT(n, 'Audio Out', EB), AIN(n, 'Audio In', EB), R('in', RFT, 'RP-SMA', 2, 'Antenna'), R('io', DAN, 'RJ45', 1, 'Dante'), LAN(1, 'Control'), R('in', PWR, 'DC jack', 1, '12 V DC In'), PH()],
      'Multi-channel DECT receiver for meeting rooms, with Dante. Check: ports.', None, False, dante=dn)
B.write()
