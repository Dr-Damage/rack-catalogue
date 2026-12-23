#!/usr/bin/env python3
"""Loudspeaker amplifiers and system processors from the big live sound and install makers (added 2026-12-23).

  l-acoustics.json   LA amplified controllers, P1, LC16D, LS10, L-ISA Processor II
  dbaudio.json       D series amplifiers, DS10 / DS20 / DS100 network units
  powersoft.json     X, T, Unica, Quattrocanali, Duecanali, Ottocanali, Mezzo and older K series
  labgruppen.json    PLM+, D series, E, C, FP+ and Lake LM processors
  nexo.json  martinaudio.json  meyersound.json  crown.json  linea.json  rcf.json  bose.json  dynacord-more.json

Speaker outputs are modelled one port per connector on touring amps (speakON) and one port per channel on install amps
(Euroblock), because that is how they are cabled. See pro_audio_lib.py for the house rules."""
from pro_audio_lib import *
B = Book()
MIL = lambda p='Milan / AVB (Pri/Sec)': LAN(2, p, 'etherCON')
MAN = lambda x: f'{x} data sheet'

# ======================= L-Acoustics =======================
a = B.brand('l-acoustics.json', 'L-Acoustics', 'https://www.l-acoustics.com/products/', 'lac-')
AC_, LP = 'amplifier', 'https://www.l-acoustics.com/products/'
CAT_AMP = 'audio'
a('la7-16i', 'LA7.16i', 'LA7.16i 16-channel installation amplified controller', 'Amplified controllers', 'audio', 2,
  [SPK(16, 'Speaker Out', EB), MIL('Milan-AVB / AES67 (Pri/Sec)'), AESI(1, 'AES/EBU In', EB), AESO(1, 'AES/EBU Link', EB),
   R('in', PWR, EB, 1, '24 V DC Backup In'), GPIO(3), R('io', USB, 'Micro-USB', 1, 'USB Service'), AC('powerCON 32 A')],
  '16 x 16 amplified controller for fixed installs. The 16 speaker channels leave on eight 4-point terminal blocks (two channels each). '
  'AES/EBU, GPIO and the 24 V DC backup share one 12-point block.', 'L-Acoustics LA7.16i owner\'s manual', True, u=LP + 'la7-16i/', kg=14.5, d=407, watts=2800)
a('la7-16', 'LA7.16', 'LA7.16 16-channel touring amplified controller', 'Amplified controllers', 'audio', 2,
  [R('out', AN, 'SC32 multipin', 1, 'Speaker Out 1-16'), MIL('Milan-AVB / AES67 (Pri/Sec)'), AIN(1, 'AES3 / Analogue In', EB), LINK(1, 'AES3 / Analogue Link', EB),
   R('in', PWR, EB, 1, '24 V DC Backup In'), GPIO(3), AC('powerCON 32 A')],
  '16 x 16 touring amplified controller; all 16 speaker channels are on one SC32 connector.', 'L-Acoustics product page', True, u=LP + 'la7-16/', kg=15.8, d=407)
a('la1-16i', 'LA1.16i', 'LA1.16i 16-channel installation amplified controller', 'Amplified controllers', 'audio', 1,
  [SPK(16, 'Speaker Out', EB), MIL('Milan-AVB / AES67 (Pri/Sec)'), AIN(1, 'AES3 / Analogue In', EB), LINK(1, 'AES3 / Analogue Link', EB),
   R('in', PWR, EB, 1, '24 V DC Backup In'), GPIO(3), AC('IEC (V-lock)')],
  'Low-power 16-channel controller for small installed speakers. Speaker channels leave on eight 4-point terminal blocks (two each).',
  'L-Acoustics product page', True, u=LP + 'la1-16i/', kg=5.6)
a('la2xi', 'LA2Xi', 'LA2Xi 4-channel installation amplified controller', 'Amplified controllers', 'audio', 1,
  [SPK(4, 'Speaker Out', EB), MIL(), AIN(4, 'Analogue In', EB), AESO(2, 'AES3 Link', EB), GPIO(4),
   R('in', PWR, EB, 1, '24 V DC Backup In'), AC('IEC (V-lock)')],
  '4 x 4 amplified controller for fixed installs. Two of the four analogue inputs can be switched to AES3. Check: mains inlet type.',
  'L-Acoustics product page', True, u=LP + 'la2xi/', kg=4.4)
a('la4x', 'LA4X', 'LA4X 4-channel amplified controller', 'Amplified controllers', 'audio', 2,
  [SPK(4), MIL(), AIN(4, 'Analogue / AES3 In'), LINK(4, 'Analogue / AES3 Link'), AC('powerCON')],
  '4 x 4 amplified controller, 4 x 1000 W. Two of the XLR inputs can be switched to AES3. Check: mains inlet type.', 'L-Acoustics product page', True,
  u=LP + 'la4x/', kg=11.3)
a('la12x', 'LA12X', 'LA12X 4-channel amplified controller', 'Amplified controllers', 'audio', 2,
  [SPK(2, 'Speaker Out (2 ch each)'), R('out', AN, 'CA-COM (8-pin)', 1, 'Speaker Out 1-4 (CA-COM)'), MIL(), AIN(4, 'Analogue / AES3 In'),
   LINK(4, 'Analogue / AES3 Link'), AC('powerCON 32 A')],
  '4 x 4 amplified controller, 4 x 3300 W at 2.7 ohm. Speakers leave on two 4-point speakON (two channels each) or one 8-point CA-COM. '
  'Two of the XLR inputs can be switched to AES3.', 'L-Acoustics product page', True, u=LP + 'la12x/', kg=14.5)
a('la8', 'LA8', 'LA8 4-channel amplified controller', 'Amplified controllers', 'audio', 2,
  [SPK(2, 'Speaker Out (2 ch each)'), R('out', AN, 'CA-COM (8-pin)', 1, 'Speaker Out 1-4 (CA-COM)'), AIN(2), LINK(2), LAN(2, 'L-NET'), AC('powerCON 32 A')],
  'Discontinued 2 in, 4 out amplified controller, still common in touring racks. Check: mains inlet type.', 'L-Acoustics LA8 user manual', True,
  u=LP + 'la8/', kg=12.2, d=428)
a('la4', 'LA4', 'LA4 4-channel amplified controller', 'Amplified controllers', 'audio', 2,
  [SPK(4), AIN(2), LINK(2), LAN(2, 'L-NET'), AC('powerCON')],
  'Discontinued 2 in, 4 out amplified controller. Check: speaker connector count and mains inlet.', None, False, u=LP + 'la4/', d=428)
a('p1', 'P1', 'P1 AVB processor and measurement platform', 'Processors', 'audio', 1,
  [MIL(), AIN(4, 'Line In'), AOUT(4, 'Line Out'), AESI(2), AESO(2), F('in', AN, 'XLR3F', 4, 'Mic/Line In'), PH(), R('io', GP, 'DB9', 1, 'GPIO'), AC()],
  'System processor for L-Acoustics rigs: matrix, delay and EQ on Milan-AVB, AES and analogue, plus four measurement mic inputs on the front.',
  'L-Acoustics product page', True, u=LP + 'p1/', kg=3.7)
a('lc16d', 'LC16D', 'LC16D network audio converter', 'Processors', 'audio', 1,
  [LAN(2, 'AVB / AES67 (Pri/Sec)', 'etherCON'), AESI(1, 'AES In 1-16', 'DB25')] + COAXM() + WCK() + [GPIO(1), AC('IEC (V-lock)')],
  'Converts MADI (64 ch) or AES/EBU (16 ch) to AVB and AES67. Also runs from PoE.', 'L-Acoustics product page', True, u=LP + 'lc16d/', kg=2, watts=12)
a('ls10', 'LS10', 'LS10 AVB switch', 'Network', 'network', 1,
  [F('io', ETH, 'etherCON', 5, 'AVB Port (front)'), R('io', ETH, 'etherCON', 3, 'AVB Port (rear)'), R('io', SFP, 'SFP', 2, 'SFP'),
   R('in', PWR, EB, 1, '24 V DC In'), R('out', PWR, EB, 1, '24 V DC Out'), GPIO(1, 'GPO'), AC()],
  'Milan / AVB switch, half rack width: eight etherCON and two SFP ports. Two fit side by side in 1U.', 'L-Acoustics product page', True, w=6, u=LP + 'ls10/', kg=1.5, watts=20)
a('l-isa-processor-ii', 'L-ISA Processor II', 'L-ISA Processor II immersive sound processor', 'L-ISA', 'audio', 3,
  [MIL('Milan-AVB (Pri/Sec)'), AESI(1), AESO(1)] + COAXM(3, 1) + WCK() + [LAN(1, 'Control'), R('io', USB, 'USB-A', 2, 'USB'),
   R('out', 'HDMI', 'HDMI', 1, 'Monitor'), PH(), AC('IEC C14', 2)],
  'Object-based mixing processor for L-ISA systems, up to 128 in and 128 out. Dual power supplies. Check: MADI coax and optical split.', 'L-Acoustics product page', True,
  u=LP + 'l-isa-processor/', kg=11, watts=350)

# ======================= d&b audiotechnik =======================
a = B.brand('dbaudio.json', 'd&b audiotechnik', 'https://www.dbaudio.com/global/en/products/all/product-types/amplifiers/', 'db-')
DU = 'https://www.dbaudio.com/global/en/products/all/product-types/amplifiers/'
def touring(id, name, nt, kg, d, w, mains, **kw):
    a(id.lower(), id, f'{id} 4-channel amplifier', 'Touring amplifiers', 'audio', 2,
      [SPK(4, 'Speaker Out A-D'), SPK(2, 'Mix / 2-way Out'), SPK(1, '4-channel Out', NL8), AIN(4), LINK(4), AESI(2, 'AES In (D1/2, D3/4)'), AESO(2, 'AES Link (D1/2, D3/4)'),
       LAN(2, 'Ethernet / Milan (Pri/Sec)', 'etherCON'), AC(mains)], nt, MAN('d&b ' + id), True, u=DU + id.lower() + '/', kg=kg, d=d, watts=w)
touring('D40', '', 'Four-channel touring amplifier with built-in processing and Milan. 2900 W peak mains draw.', 13.8, 512, 2900, 'powerCON TRUE1 TOP')
touring('D25', '', 'Four-channel touring amplifier with built-in processing and Milan. 2275 W peak mains draw.', 13.8, 512, 2275, 'powerCON TRUE1 TOP')
touring('D90', '', 'High-power four-channel touring amplifier with built-in processing and Milan. 3650 W peak mains draw.', 18.8, 465, 3650, 'powerCON 32 A')
def install(id, kg, w):
    a(id.lower(), id, f'{id} 4-channel installation amplifier', 'Installation amplifiers', 'audio', 2,
      [SPK(4, 'Speaker Out A-D', EB), AIN(4, 'Analogue In / Link', EB), AESI(2, 'AES In (D1/2, D3/4)', EB), AESO(2, 'AES Link (D1/2, D3/4)', EB),
       LAN(2, 'Ethernet / Milan (Pri/Sec)', 'etherCON'), R('in', GP, EB, 8, 'GPI'), R('out', GP, EB, 4, 'GPO'), R('out', GP, EB, 1, 'Fault'),
       AC('powerCON TRUE1 TOP')],
      f'Four-channel installation amplifier with Milan; all audio and control on Euroblock plugs. {w} W peak mains draw. Speaker outputs are two 4-pin plugs (A/B and C/D).',
      MAN('d&b ' + id), True, u=DU + id.lower() + '/', kg=kg, d=465, watts=w)
install('40D', 13.3, 2900); install('25D', 13.3, 2275)
def inst2(id, kg, d, ver, nt=''):
    a(id.lower(), id, f'{id} 4-channel installation amplifier', 'Installation amplifiers', 'audio', 2,
      [SPK(4, 'Speaker Out A-D', EB), SPK(2, 'Mix Top/Sub Out', EB), AIN(4, 'Analogue In / Link', EB), AESI(2, 'AES In (D1/2, D3/4)', EB),
       AESO(2, 'AES Link (D1/2, D3/4)', EB), LAN(2, 'Ethernet'), R('io', OTH, 'RJ45', 2, 'CAN (dbCAN)'), GPIO(5, 'GPIO'), R('out', GP, EB, 1, 'Fault'), AC('powerCON')],
      'Four-channel installation amplifier with built-in processing. Remote control over CAN or Ethernet.' + nt, MAN('d&b 30D'), ver,
      u=DU + id.lower() + '/', kg=kg, d=d)
inst2('30D', 10.6, 435, True); inst2('10D', 10.6, 435, False, ' Check: same rear panel as the 30D assumed.')
a('5d', '5D', '5D 4-channel compact amplifier', 'Installation amplifiers', 'audio', 1,
  [SPK(4, 'Speaker Out A-D', EB), AIN(4, 'Analogue In / Link', EB), R('io', DAN, 'RJ45', 2, 'Dante / Ethernet'), R('in', GP, EB, 4, 'GPI'),
   R('out', GP, EB, 1, 'Fault'), AC()],
  'Half rack width (9.5 inch), 4 x 600 W with Dante. Two fit side by side in 1U with the d&b rack kit. Check: GPI count.', MAN('d&b 5D'), True, w=6, u=DU + '5d/',
  kg=4.6, d=435, dante=(4, 4))
a('d80', 'D80', 'D80 4-channel amplifier', 'Touring amplifiers', 'audio', 2,
  [SPK(4, 'Speaker Out A-D'), SPK(1, '4-channel Out', NL8), AIN(4), LINK(4), AESI(2, 'AES In (D1/2, D3/4)'), AESO(2, 'AES Link (D1/2, D3/4)'),
   R('io', OTH, 'RJ45', 2, 'CAN (dbCAN)'), LAN(2, 'Ethernet', 'etherCON'), AC('powerCON 32 A')],
  'High-power four-channel touring amplifier, 4 x 4000 W at 4 ohm.', MAN('d&b D80'), True, u=DU + 'd80/', kg=19, d=530)
a('d20', 'D20', 'D20 4-channel amplifier', 'Touring amplifiers', 'audio', 2,
  [SPK(4, 'Speaker Out A-D'), SPK(2, 'Mix Top/Sub Out'), SPK(1, '4-channel Out', NL8), AIN(4), LINK(4), AESI(2, 'AES In (D1/2, D3/4)'), AESO(1, 'AES Link'),
   R('io', OTH, 'RJ45', 2, 'CAN (dbCAN)'), LAN(2, 'Ethernet', 'etherCON'), AC('powerCON')],
  'Four-channel touring amplifier, 4 x 1600 W at 4 ohm.', MAN('d&b D20'), True, u=DU + 'd20/', kg=10.8, d=460)
a('d6', 'D6', 'D6 2-channel amplifier', 'Touring amplifiers', 'audio', 2,
  [SPK(2, 'Speaker Out A-B'), AIN(4), LINK(4), AESI(2), AESO(2, 'AES Link'), R('io', OTH, 'RJ45', 2, 'CAN (dbCAN)'), R('io', USB, 'USB-B', 1, 'Service'), AC('powerCON')],
  'Two-channel amplifier for smaller systems, 2 x 600 W at 4 ohm. Check: discontinued. Check: number of XLR inputs in use.', MAN('d&b D6'), True, u=DU + 'd6/', kg=8, d=353)
a('d12', 'D12', 'D12 2-channel amplifier', 'Touring amplifiers', 'audio', 3,
  [SPK(2, 'Speaker Out A-B'), AIN(2), LINK(2), AESI(1), AESO(1, 'AES Link'), R('io', OTH, 'RJ45', 2, 'CAN (dbCAN)'), AC('powerCON 32 A')],
  'Discontinued two-channel touring amplifier, still common in hire racks. Check: every port, taken from general knowledge of the unit.', None, False, u=DU, d=353)
MT = 'https://www.dbaudio.com/global/en/products/all/product-types/'
a('ds10', 'DS10', 'DS10 audio network bridge', 'Network', 'audio', 1,
  [AESO(8, 'AES Out'), AESI(2, 'AES In'), R('io', DAN, 'etherCON', 5, 'Dante / Ethernet'), AC('powerCON')],
  'Turns 16 Dante channels into eight AES3 outputs for d&b amplifiers, with a built-in 5-port switch and two AES3 inputs back to Dante.', MAN('d&b DS10'), True,
  u=MT + 'networks/ds10/', kg=3.75, d=232, dante=(4, 16))
a('ds20', 'DS20', 'DS20 Milan audio network bridge', 'Network', 'audio', 1,
  [AESO(8, 'AES Out'), AESI(2, 'AES In'), LAN(5, 'Milan / Ethernet', 'etherCON'), AC('powerCON')],
  'Turns 16 Milan channels into eight AES3 outputs for d&b amplifiers, with a built-in switch. Check: port faces.', MAN('d&b DS20'), True,
  u=MT + 'networks/ds20/', kg=3.8, d=232)
a('ds100', 'DS100', 'DS100 signal engine (Soundscape)', 'Soundscape', 'audio', 3,
  [DANTE(), LAN(1, 'Control'), R('io', USB, 'USB-A', 1, 'USB 3.0'), AC()],
  'Matrix and object-based positioning processor: up to 128 Dante inputs and 64 outputs.', MAN('d&b DS100'), True, u=MT + 'signal-processing/ds100/',
  kg=11.2, d=481, watts=400, dante=(64, 128))
a('ds100m', 'DS100M', 'DS100M signal engine, Milan (Soundscape)', 'Soundscape', 'audio', 3,
  [LAN(2, 'Milan (Pri/Sec)'), LAN(2, 'Control')] + COAXM() + WCK() + [R('io', USB, 'USB-A', 2, 'USB'), AC()],
  'Milan version of the DS100 matrix and positioning processor, with MADI.', MAN('d&b DS100M'), True, u=MT + 'signal-processing/ds100m/', kg=11)

# ======================= Powersoft =======================
a = B.brand('powersoft.json', 'Powersoft', 'https://www.powersoft.com/en/products/', 'psoft-')
PU = 'https://www.powersoft.com/en/products/'
a('x8', 'X8', 'X8 8-channel touring amplifier', 'X series', 'audio', 2,
  [SPK(4, 'Speaker Out (2 ch each)'), AIN(8), AESI(4), DANTE(2, 'RJ45'), LAN(2, 'Control (ETH1/2)', 'etherCON'), AC('Phoenix PC 5 (screw terminal)')],
  'Eight-channel touring amplifier with processing and Dante, one or three-phase mains. Each speakON carries two channels. Its Dante receives 16 channels, primary and secondary.',
  'Powersoft X4 / X8 user manual', True, u=PU + 'touring-amps/x-series/x8', kg=24, d=495, watts=5000, dante=(0, 16))
a('x4', 'X4', 'X4 4-channel touring amplifier', 'X series', 'audio', 2,
  [SPK(2, 'Speaker Out (2 ch each)'), AIN(4), AESI(2), DANTE(2, 'RJ45'), LAN(2, 'Control (ETH1/2)', 'etherCON'), AC('Phoenix PC 5 (screw terminal)')],
  'Four-channel version of the X8. Check: Powersoft calls it one rack unit in one place, but its published height is 88 mm (2U).', 'Powersoft X4 / X8 user manual', True,
  u=PU + 'touring-amps/x-series/x4', kg=15, d=495, dante=(0, 16))
a('x4l', 'X4L', 'X4L 4-channel high-power touring amplifier', 'X series', 'audio', 2,
  [SPK(2, 'Speaker Out (2 ch each)'), AIN(4), AESI(2), DANTE(2, 'RJ45'), LAN(2, 'Control (ETH1/2)', 'etherCON'), AC('Phoenix PC 5 (screw terminal)')],
  'High-power four-channel amplifier, 4 x 8200 W at 2 ohm. Check: Dante is an option; speaker connectors assumed to match the X4.', None, False,
  u=PU + 'touring-amps/x-series/x4l', d=495, dante=(0, 16))
for id, ch, kg, w in (('T302', 2, 6.7, None), ('T602', 2, 7.5, None), ('T304', 4, 7.1, None), ('T604', 4, 7.5, None)):
    base = [SPK(2, 'Speaker Out' if ch == 2 else 'Speaker Out (2 ch each)'), AIN(ch), AC('IEC C20')] + ([LINK(2)] if ch == 2 else [AESI(1), AESO(1, 'AES Link')])
    a(id.lower(), id, f'{id} {ch}-channel touring amplifier', 'T series', 'audio', 1, base + [LAN(1, 'Control')],
      f'Compact {ch}-channel touring amplifier with processing. Check: control network socket.', 'Powersoft T series data sheet', True, u=PU + 'touring-amps/t-series', kg=kg, d=405)
    if ch == 4:
        a(id.lower() + '-dante', id + ' Dante', f'{id} Dante {ch}-channel touring amplifier', 'T series', 'audio', 1, base + [DANTE(2, 'RJ45')],
          'Four-channel T series amplifier with Dante. Check: Dante socket count.', 'Powersoft T series data sheet', False, u=PU + 'touring-amps/t-series', kg=kg, d=405, dante=(0, 4))
UN = [('1K8', 8, None), ('2K8', 8, None), ('4K8', 8, None), ('8K8', 8, None), ('2K4', 4, None), ('5K4', 4, None), ('9K4', 4, 1450), ('12K4', 4, 1940), ('16K4', 4, 2550)]
for id, ch, w in UN:
    if id == '2K4': continue
    a('unica-' + id.lower(), 'Unica ' + id, f'Unica {id} {ch}-channel installation amplifier', 'Unica', 'audio', 1,
      [SPK(ch, 'Speaker Out', 'Phoenix'), AIN(ch, 'Analogue In', 'Phoenix'), R('io', DAN, 'RJ45', 3, 'Dante / AES67 / Control'), R('in', GP, 'Phoenix', 1, 'GPI'),
       R('out', GP, 'Phoenix', 1, 'GPO'), R('io', USB, 'USB-A', 1, 'USB-A'), R('io', USB, 'USB-C', 1, 'USB-C'), AC('IEC C20')],
      f'{ch}-channel installation amplifier with processing, Dante and AES67 (8 x 8) and a built-in three-port switch.' + (f' Draws {w} W at 1/8 power into 4 ohm.' if w else '')
      + ' Check: USB faces.', 'Powersoft Unica specification sheet', True, u=PU + 'install-amps/unica', kg=7.9, d=400, watts=w, dante=(8, 8))
for id, w in (('1204', 251), ('2404', 405), ('4804', 840), ('8804', 1676)):
    core = [SPK(4, 'Speaker Out', 'Phoenix'), AIN(4, 'Analogue In', 'Phoenix'), R('in', GP, 'Phoenix', 4, 'GPI'), R('out', GP, 'Phoenix', 4, 'Alarm / GPO'), AC('IEC C20')]
    a('quattrocanali-' + id, 'Quattrocanali ' + id, f'Quattrocanali {id} 4-channel installation amplifier', 'Quattrocanali', 'audio', 1, core,
      f'Four-channel installation amplifier. {w} W mains draw at 1/8 power.  Check: GPIO count.'.replace('  ', ' '), 'Powersoft Quattrocanali data sheet', True, u=PU + 'install-amps/quattrocanali-series', kg=7, d=358, watts=w)
    a('quattrocanali-' + id + '-dspd', f'Quattrocanali {id} DSP+D', f'Quattrocanali {id} DSP+D 4-channel amplifier with Dante', 'Quattrocanali', 'audio', 1,
      core + [R('io', DAN, 'RJ45', 1, 'Dante / Control')], f'Quattrocanali {id} with processing and Dante (four channels). {w} W mains draw at 1/8 power. Check: GPIO count.',
      'Powersoft Quattrocanali data sheet', True, u=PU + 'install-amps/quattrocanali-series', kg=7, d=358, watts=w, dante=(0, 4))
for id, w in (('804', None), ('1604', None), ('4804', 753), ('6404', None)):
    core = [SPK(2, 'Speaker Out', 'Phoenix'), AIN(2, 'Main In', 'Phoenix'), AIN(2, 'Aux In', 'Phoenix'), R('out', GP, 'Phoenix', 2, 'Alarm'), R('in', GP, 'Phoenix', 2, 'GPI'), AC('IEC C20')]
    a('duecanali-' + id, 'Duecanali ' + id, f'Duecanali {id} 2-channel installation amplifier', 'Duecanali', 'audio', 1, core,
      'Two-channel installation amplifier with a main and a backup input per channel.' + (f' {w} W mains draw at 1/8 power into 4 ohm.' if w else '') + ' Check: GPIO count and depth.', 'Powersoft Duecanali product page', False, u=PU + 'install-amps/duecanali-series', kg=7, d=358, watts=w)
    a('duecanali-' + id + '-dspd', f'Duecanali {id} DSP+D', f'Duecanali {id} DSP+D 2-channel amplifier with Dante', 'Duecanali', 'audio', 1, core + [R('io', DAN, 'RJ45', 1, 'Dante / Control')],
      'Two-channel installation amplifier with processing and Dante. Check: GPIO count and Dante channels.', 'Powersoft Duecanali product page', False, u=PU + 'install-amps/duecanali-series', kg=7, d=358, watts=w, dante=(0, 2))
for id in ('4K4', '8K4', '12K4'):
    core = [SPK(8, 'Speaker Out', 'Phoenix'), AIN(8, 'Analogue In', 'Phoenix'), R('out', GP, 'Phoenix', 8, 'Alarm'), R('out', PWR, 'Phoenix', 1, '24 V Out'), AC('IEC C20')]
    a('ottocanali-' + id.lower(), 'Ottocanali ' + id, f'Ottocanali {id} 8-channel installation amplifier', 'Ottocanali', 'audio', 2, core,
      'Eight-channel installation amplifier, now end of life. Check: alarm contacts.', 'Powersoft Ottocanali data sheet', False, u=PU + 'install-amps/ottocanali-series', kg=14, d=358)
    a('ottocanali-' + id.lower() + '-dspd', f'Ottocanali {id} DSP+D', f'Ottocanali {id} DSP+D 8-channel amplifier with Dante', 'Ottocanali', 'audio', 2, core + [DANTE(2, 'RJ45')],
      'Eight-channel installation amplifier with processing and Dante, now end of life. Check: alarm contacts and Dante socket count.', 'Powersoft Ottocanali data sheet', False,
      u=PU + 'install-amps/ottocanali-series', kg=14, d=358, dante=(0, 8))
for id, ch, w in (('322', 2, 160), ('324', 4, 320), ('602', 2, 600), ('604', 4, 600)):
    for sfx, nm, dn in (('A', '', None), ('A+', ' with processing', None), ('AD', ' with processing and Dante', (4, 4))):
        a(f"mezzo-{id}-{sfx.lower().replace('+', 'plus')}", f'Mezzo {id} {sfx}', f'Mezzo {id} {sfx} {ch}-channel amplifier{nm}', 'Mezzo', 'audio', 1,
          [SPK(ch, 'Speaker Out', 'Phoenix'), AIN(ch, 'Analogue In', 'Phoenix'), R('in', GP, 'Phoenix', 1, 'GPI')] + ([R('io', DAN, 'RJ45', 2, 'Dante / AES67')] if dn else [LAN(1, 'Control')] if sfx == 'A+' else []) + [AC()],
          f'Half rack width {ch}-channel installation amplifier{nm}. Two fit side by side in 1U. Check: input connector and GPI count.', 'Powersoft Mezzo product page', False, w=6, u=PU + 'install-amps/mezzo', dante=dn)
for id, ru, kg in (('K2', 1, 8), ('K3', 1, 8), ('K6', 1, 8.5), ('K8', 1, 12), ('K10', 1, 12), ('K20', 1, 12)):
    a(id.lower() + '-dspaesop', id + ' DSP+AESOP', f'{id} DSP+AESOP 2-channel touring amplifier', 'K series', 'audio', ru,
      [SPK(2), AIN(2), LINK(2), LAN(2, 'AESOP / Control'), AC('IEC C20' if id in ('K2', 'K3') else 'AMP CPC 45 A')],
      'Older two-channel touring amplifier, still common in hire racks; the DSP+AESOP version adds processing and two network ports. Check: ports, weight and mains inlet.', None, False,
      u=PU + 'touring-amps/k-series', kg=kg, d=475)

# ======================= Lab.gruppen and Lake =======================
a = B.brand('labgruppen.json', 'Lab.gruppen', 'https://www.labgruppen.com/', 'labg-')
for id, kg, sp in (('20K44', 17, 1), ('12K44', 16.5, 1), ('5K44', 11.4, 0)):
    for v, vn in ((('sp', 'speakON'), ('bp', 'binding post')) if sp else (('sp', 'speakON'),)):
        spk = [SPK(2, 'Speaker Out (2 ch each)', 'speakON NLT4'), SPK(1, 'Speaker Out 1-4', 'speakON NLT8')] if (sp and v == 'sp') else \
              [SPK(4, 'Speaker Out', 'Binding post')] if sp else [SPK(4, 'Speaker Out', 'speakON NLT4'), SPK(4, 'Speaker Out (binding post)', 'Binding post')]
        a(f'plm-{id.lower()}' + (f'-{v}' if sp else ''), f'PLM {id}' + (f' {v.upper()}' if sp else ''), f'PLM {id} 4-channel amplifier with Lake processing' + (f' ({vn} outputs)' if sp else ''), 'PLM+', 'audio', 2,
          spk + [AIN(4), AESI(2), R('io', DAN, 'etherCON', 2, 'Dante / AES67 (Pri/Sec)'), AC('powerCON 32 A' if sp else 'IEC C20')],
          'Four-channel touring amplifier with Lake processing, Dante 8 x 8 and AES67.', 'Lab.gruppen PLM+ data sheet', True, kg=kg, d=424, dante=(8, 8))
for id, kg in (('200:4L', 16.5), ('120:4L', 15.8), ('80:4L', 14.5)):
    a('d' + id.replace(':', '-').lower(), 'D ' + id, f'D {id} 4-channel installation amplifier with Lake processing', 'D series', 'audio', 2,
      [SPK(4, 'Speaker Out', 'Screw terminal'), AIN(4, 'Analogue In', EB), AESI(2, 'AES3 In', EB), R('io', DAN, 'etherCON', 2, 'Dante (Pri/Sec)'), GPIO(1), AC('powerCON 32 A')],
      'Four-channel installation amplifier with Lake processing and Dante 8 x 8. Check: GPIO.', 'Lab.gruppen D series data sheet', True, kg=kg, d=424, dante=(8, 8))
for id in ('40:4L', '20:4L', '10:4L'):
    a('d' + id.replace(':', '-').lower(), 'D ' + id, f'D {id} 4-channel installation amplifier with Lake processing', 'D series', 'audio', 1,
      [SPK(4, 'Speaker Out', 'Screw terminal'), AIN(4, 'Analogue In', EB), AESI(2, 'AES3 In', EB), R('io', DAN, 'RJ45', 2, 'Dante (Pri/Sec)'), GPIO(1), AC('IEC C20')],
      'Smaller four-channel installation amplifier with Lake processing and Dante. Check: rack height, GPIO and mains inlet.', None, False, dante=(8, 8))
for id, ch, ru in (('E 2:2', 2, 1), ('E 4:2', 2, 1), ('E 5:4', 4, 1), ('E 8:2', 2, 1), ('E 10:4', 4, 1), ('E 12:2', 2, 1)):
    a(id.lower().replace(' ', '').replace(':', '-'), id, f'{id} {ch}-channel installation amplifier', 'E series', 'audio', ru,
      [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), GPIO(1), AC()], 'Compact energy-saving installation amplifier. Check: ports and size.', None, False)
for id in ('FP 6000Q', 'FP 10000Q', 'FP 14000'):
    ch = 4 if id.endswith('Q') else 2
    a(id.lower().replace(' ', ''), id, f'{id} {ch}-channel touring amplifier', 'FP+', 'audio', 2,
      [SPK(ch), AIN(ch), LAN(2, 'NomadLink'), AC('Screw terminal' if id != 'FP 6000Q' else 'IEC C20')], 'Touring amplifier found in many hire racks. Check: ports and mains inlet.', None, False, kg=12)
a = B.brand('labgruppen.json', 'Lake', 'https://www.lakeprocessing.com/', 'lake-')
a('lm44', 'LM 44', 'LM 44 digital audio processor', 'LM', 'audio', 1,
  [AIN(4), AOUT(4), R('io', AES, 'DB25', 1, 'AES 8 In / 8 Out'), R('io', DAN, 'etherCON', 2, 'Dante (Pri/Sec)'), R('io', GP, 'DB9', 1, 'GPIO'), AC('IEC (V-lock)')],
  'System processor with Lake processing: four analogue in and out, eight AES in and out, Dante 8 x 8.', 'Lab.gruppen LM 44 operation manual', True, kg=5, d=290, dante=(8, 8))
a('lm26', 'LM 26', 'LM 26 digital audio processor', 'LM', 'audio', 1,
  [AIN(2, 'Analogue / AES In'), AOUT(6), AESO(3), R('io', DAN, 'etherCON', 2, 'Dante (Pri/Sec)'), GPIO(1), AC('IEC (V-lock)')],
  'System processor with Lake processing, 2 in and 6 out. Check: AES and GPIO connectors.', None, False, kg=5, d=290, dante=(8, 8))

# ======================= NEXO =======================
a = B.brand('nexo.json', 'NEXO', 'https://www.nexo-sa.com/', 'nexo-')
for id, ru, n, kg in (('NXAMP4x1mk2', 2, 1, 15.7), ('NXAMP4x2mk2', 2, 1, 16.1), ('NXAMP4x4mk2', 3, 2, 24.9)):
    a(id.lower(), id, f'{id} 4-channel powered controller', 'NXAMPmk2', 'audio', ru,
      [SPK(4), AIN(4), R('io', OTH, 'Card slot', 1, 'Network card slot (Dante, AES67, EtherSound)'), R('io', RS, 'DB9', 1, 'RS-232'), R('io', GP, 'DB25', 1, 'GPIO'), AC('powerCON', n)],
      'Four-channel amplifier and processor for NEXO loudspeakers. Dante, AES/EBU or EtherSound come on an optional card.' + (' Two mains inlets.' if n == 2 else ''), 'NEXO and Yamaha NXAMPmk2 product pages', True, kg=kg, d=502)
a('dtdcontroller-t', 'DTDcontroller-T', 'DTDcontroller TD loudspeaker controller', 'DTD', 'audio', 1,
  [AIN(2), AOUT(3), R('in', AES, 'RCA', 1, 'S/PDIF In'), R('io', USB, 'USB-B', 1, 'USB Audio In'), AC()], 'Two in, three out loudspeaker controller, half rack width. Check: ports.', None, False, w=6)
for id in ('DTDAMP4x0.7', 'DTDAMP4x1.3'):
    a(id.lower().replace('.', '-'), id, f'{id} 4-channel amplifier', 'DTD', 'audio', 1, [SPK(4), AIN(4), AC('powerCON')], 'Four-channel amplifier for use with the DTDcontroller. Check: ports.', None, False)

# ======================= Martin Audio =======================
a = B.brand('martinaudio.json', 'Martin Audio', 'https://martin-audio.com/products/electronics/', 'martin-')
MB = 'Martin Audio electronics brochure'
for id, ch in (('iK41', 4), ('iK42', 4), ('iK81', 8)):
    a(id.lower(), id, f'{id} {ch}-channel amplifier with processing', 'iKON', 'audio', 2,
      [SPK(4, 'Speaker Out' if ch == 4 else 'Speaker Out (2 ch each)'), AIN(4), LINK(4), AESI(1), AESO(1, 'AES Link'), DANTE(2, 'RJ45'), LAN(1, 'VU-NET Control'), AC('powerCON 32 A')],
      f'{ch}-channel amplifier with processing and Dante, for Martin Audio systems. Check: mains inlet.', MB, True, kg=12.5, d=441, dante=(0, ch))
for id, ch, kg in (('VIA2502', 2, 8), ('VIA5002', 2, 10), ('VIA2004', 4, 8), ('VIA5004', 4, 10)):
    a(id.lower(), id, f'{id} {ch}-channel amplifier', 'VIA', 'audio', 2, [SPK(ch), AIN(ch), LINK(ch), AC('powerCON')],
      f'{ch}-channel class D amplifier. Check: rack height and mains inlet.', MB, False, kg=kg)
for id, o in (('DX0.4', 4), ('DX0.6', 6)):
    a(id.lower().replace('.', '-'), id, f'{id} system controller', 'DX', 'audio', 1,
      [AIN(2), AOUT(o), LAN(1), R('io', 'RS-422', 'RJ45', 2, 'RS-485'), F('io', USB, 'USB-B', 1, 'USB'), AC()], f'Two in, {o} out loudspeaker controller.', MB, True, kg=3, d=230)
a('dx4-0', 'DX4.0', 'DX4.0 network system controller', 'DX', 'audio', 1,
  [AIN(4), AOUT(8), DANTE(2, 'RJ45'), LAN(1), AIN(1, 'Aux In', 'Phoenix'), AC()], 'Four in, eight out loudspeaker controller with Dante.', MB, True, kg=2.7, d=184, dante=(4, 4))

# ======================= Meyer Sound =======================
a = B.brand('meyersound.json', 'Meyer Sound', 'https://meyersound.com/products/', 'meyer-')
GX = 'Meyer Sound GALAXY user guide'
AVB2 = LAN(2, 'AVB / Milan Network')
a('galaxy-408', 'GALAXY 408', 'GALAXY 408 network platform', 'GALAXY', 'audio', 1,
  [AIN(2, 'Analogue / AES In (A, C)'), AIN(2, 'Analogue In (B, D)'), AOUT(8), AVB2, R('io', OTH, 'XLR3F', 1, 'SIM Bus'), AC('powerCON')],
  'Loudspeaker system processor, 4 in and 8 out, with AVB.', GX, True, u='https://meyersound.com/product/galaxy/')
a('galaxy-816', 'GALAXY 816', 'GALAXY 816 network platform', 'GALAXY', 'audio', 2,
  [AIN(4, 'Analogue / AES In (A, C, E, G)'), AIN(4, 'Analogue In (B, D, F, H)'), AOUT(16), AVB2, R('io', OTH, 'XLR3F', 2, 'SIM Bus'), AC('powerCON')],
  'Loudspeaker system processor, 8 in and 16 out, with AVB.', GX, True, u='https://meyersound.com/product/galaxy/')
a('galaxy-816-aes3', 'GALAXY 816-AES3', 'GALAXY 816-AES3 network platform', 'GALAXY', 'audio', 2,
  [AIN(4, 'Analogue / AES In (A, C, E, G)'), AIN(4, 'Analogue In (B, D, F, H)'), AESO(8), AOUT(8), AVB2, R('in', WC, 'BNC', 1, 'Word Clock In'), AC('powerCON')],
  'GALAXY 816 with eight AES3 outputs (16 channels) and eight analogue outputs.', GX, True, u='https://meyersound.com/product/galaxy/')
a('mps-488x', 'MPS-488X', 'MPS-488X IntelligentDC power supply', 'IntelligentDC', 'audio', 1,
  [AIN(8, 'Audio In', 'Phoenix'), R('out', AN, 'Phoenix', 8, 'DC + Audio Out'), LAN(1, 'Monitoring'), AC('powerCON TRUE1 TOP')],
  'Sends 48 V DC and balanced audio down one 5-wire cable to eight self-powered loudspeakers.', 'Meyer Sound MPS-488X data sheet', True,
  u='https://docs.meyersound.com/products/en/datasheet---mps-488x.html', kg=6.9, d=412)
a('mps-488hp', 'MPS-488HP', 'MPS-488HP IntelligentDC power supply', 'IntelligentDC', 'audio', 1,
  [AIN(8, 'Audio In', 'Phoenix'), R('out', AN, 'Phoenix', 8, 'DC + Audio Out'), LAN(1, 'Monitoring'), AC('powerCON')],
  'Earlier eight-output IntelligentDC supply, 48 V DC and balanced audio on one cable per loudspeaker. Check: ports taken from the MPS-488X.', None, False)
a('mdm-832', 'MDM-832', 'MDM-832 distribution module', 'MDM', 'audio', 2,
  [AIN(8, 'Audio In'), R('out', AN, 'Multipin (Socapex type)', 8, 'Audio + AC Out'), AC('powerCON', 2)], 'Mains, audio and remote distribution for self-powered loudspeakers. Check: rack height and every connector.', None, False)

# ======================= Crown =======================
a = B.brand('crown.json', 'Crown', 'https://www.crownaudio.com/', 'crown-')
CD = 'Crown DriveCore Install data sheet'
DCI = [('2|300', 2, 8.53, 362, 'IEC C14'), ('2|600', 2, 8.53, 362, 'IEC C14'), ('4|300', 4, 9.12, 362, 'IEC C14'), ('4|600', 4, 9.12, 362, 'IEC C14'), ('8|300', 8, 10.66, 432, 'IEC C14'),
       ('2|1250', 2, 10.66, 432, 'IEC C14'), ('8|600', 8, 13.6, 483, 'IEC C20'), ('4|1250', 4, 13.6, 483, 'IEC C20'), ('2|2400', 2, 10.9, 432, 'IEC C20'), ('4|2400', 4, 13.15, 483, 'powerCON 32 A')]
def slug(s): return s.lower().replace('|', '-').replace(' ', '-').replace(':', '-').replace('.', '-').replace('/', '-').replace('+', 'plus').replace('&', '-')
for id, ch, kg, d, ac in DCI:
    core = [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB)]
    a('dci-' + slug(id) + 'n', f'DCi {id}N', f'DCi {id}N {ch}-channel network amplifier', 'DriveCore Install Network', 'audio', 2,
      core + [LAN(1, 'HiQnet / Control'), R('io', OTH, 'RJ45', 2, 'BLU link'), GPIO(8), AC(ac)],
      f'{ch}-channel installation amplifier with processing and 32-channel BLU link. Check: BLU link socket count and mains inlet.', CD, True, kg=kg, d=d)
    a('dci-' + slug(id), f'DCi {id}', f'DCi {id} {ch}-channel amplifier', 'DriveCore Install Analog', 'audio', 2, core + [GPIO(1, 'Aux'), AC(ac)],
      f'{ch}-channel analogue installation amplifier. Check: depth and weight taken from the network version.', CD, False, kg=kg, d=d)
for id in ('4|300', '4|600', '8|300', '8|600', '4|1250', '2|1250', '2|2400', '4|2400'):
    ch = int(id[0]); _, _, kg, d, ac = next(x for x in DCI if x[0] == id)
    a('dci-' + slug(id) + 'da', f'DCi {id}DA', f'DCi {id}DA {ch}-channel Dante amplifier', 'DriveCore Install DA', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), DANTE(2, 'RJ45', 'Dante / AES67'), LAN(1, 'Control'), GPIO(8), AC(ac)],
      f'{ch}-channel installation amplifier with Dante and AES67. Check: ports taken from the network version.', None, False, kg=kg, d=d, dante=(ch, ch))
for id in ('4|600BL', '4|1200BL', '2|600BL', '2|1200BL', '2|300BL', '4|300BL'):
    ch = int(id[0])
    a('cdi-' + slug(id), f'CDi {id}', f'CDi DriveCore {id} {ch}-channel amplifier', 'CDi DriveCore', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), R('io', OTH, 'RJ45', 2, 'BLU link'), LAN(1, 'Control'), GPIO(1), AC()],
      f'{ch}-channel installation amplifier with processing and BLU link. Check: ports.', None, False)
for v, c in (('S', NL4), ('B', 'Binding post')):
    a('ithd-4x3500-' + v.lower(), f'I-Tech 4x3500HD ({"speakON" if v == "S" else "binding post"})', f'I-Tech 4x3500HD 4-channel touring amplifier ({"speakON" if v == "S" else "binding post"} outputs)', 'I-Tech HD', 'audio', 2,
      [SPK(4, 'Speaker Out', c), AIN(4), LINK(4), AESI(2), AESO(2, 'AES Link'), LAN(2, 'HiQnet / AVB', 'etherCON'), AC('powerCON 32 A')],
      'Four-channel touring amplifier with processing, 4 x 4000 W at 4 ohm. Check: link outputs and network socket count.', 'Crown I-Tech HD4 data sheet', False, kg=13.2, d=431)
for id in ('I-T5000HD', 'I-T9000HD', 'I-T12000HD'):
    a(slug(id), id, f'{id} 2-channel touring amplifier', 'I-Tech HD', 'audio', 2, [SPK(2), SPK(2, 'Speaker Out (binding post)', 'Binding post'), AIN(2), LINK(2), AESI(1), LAN(1, 'HiQnet / CobraNet'), AC('IEC C20')],
      'Two-channel touring amplifier with processing. Check: ports and mains inlet.', None, False)
for id in ('XTi 1002', 'XTi 2002', 'XTi 4002', 'XTi 6002'):
    a(slug(id), id, f'{id} 2-channel amplifier', 'XTi 2', 'audio', 2, [SPK(2), SPK(2, 'Speaker Out (binding post)', 'Binding post'), AIN(2), LINK(2), R('io', USB, 'USB-B', 1, 'USB'), AC('IEC C20' if id[-4] in '46' else 'IEC C14')],
      'Two-channel portable PA amplifier with processing. Check: size and mains inlet.', None, False)
for id in ('XLS 1002', 'XLS 1502', 'XLS 2002', 'XLS 2502'):
    a(slug(id), id, f'{id} 2-channel amplifier', 'XLS DriveCore 2', 'audio', 2, [SPK(2), SPK(2, 'Speaker Out (binding post)', 'Binding post'), AIN(2), AIN(2, 'Jack In', '1/4" TRS'), AIN(2, 'RCA In', 'RCA'), AC()],
      'Two-channel lightweight PA amplifier. Check: size.', None, False)

# ======================= QSC =======================
a = B.brand('qsc.json', 'QSC', 'https://www.qsc.com/products-solutions/', 'qsc-')
CXQ = [('2K4', 4, 10.4), ('4K4', 4, 11.3), ('8K4', 4, 11.8), ('4K8', 8, 11.3), ('8K8', 8, 11.8)]
for id, ch, kg in CXQ:
    a('cx-q-' + id.lower(), 'CX-Q ' + id, f'CX-Q {id} {ch}-channel Q-SYS network amplifier', 'CX-Q', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB), MIC(ch, 'Mic/Line In', EB), LAN(2, 'Q-LAN (A/B)'), GPIO(8), AC()],
      f'{ch}-channel amplifier that joins a Q-SYS system over Q-LAN and brings {ch} mic/line inputs with it. Check: Q-LAN socket count.', 'QSC CX-Q data sheet', True, kg=kg, d=406)
    a('cx-qn-' + id.lower(), 'CX-Qn ' + id, f'CX-Qn {id} {ch}-channel Q-SYS network amplifier', 'CX-Qn', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB), LAN(2, 'Q-LAN (A/B)'), GPIO(8), AC()], f'CX-Q {id} without the analogue inputs. Check: weight and Q-LAN socket count.', 'QSC CX-Q data sheet', False, kg=kg, d=406)
for id, ch in (('SPA2-60', 2), ('SPA4-60', 4), ('SPA2-200', 2), ('SPA4-100', 4)):
    a(id.lower(), id, f'{id} {ch}-channel small amplifier', 'SPA', 'audio', 1, [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), GPIO(1), AC()], 'Half rack width installation amplifier. Check: ports.', None, False, w=6)
for id in ('PLD4.2', 'PLD4.3', 'PLD4.5'):
    a(slug(id), id, f'{id} 4-channel touring amplifier', 'PLD', 'audio', 2, [SPK(4), AIN(4), LINK(4), F('io', USB, 'USB-B', 1, 'USB'), AC('powerCON' if id != 'PLD4.5' else 'powerCON 32 A')],
      'Four-channel touring amplifier with processing. Check: ports and mains inlet.', None, False)
for id in ('CXD4.2', 'CXD4.3', 'CXD4.5'):
    a(slug(id), id, f'{id} 4-channel installation amplifier', 'CXD', 'audio', 2, [SPK(4, 'Speaker Out', EB), AIN(4, 'Analogue In', EB), GPIO(1), R('io', USB, 'USB-B', 1, 'USB'), AC()],
      'Four-channel installation amplifier with processing. Check: ports.', None, False)
    a(slug(id) + 'q', id + 'Q', f'{id}Q 4-channel Q-SYS amplifier', 'CXD-Q', 'audio', 2, [SPK(4, 'Speaker Out', EB), MIC(4, 'Mic/Line In', EB), LAN(2, 'Q-LAN (A/B)'), GPIO(1), AC()],
      'Four-channel Q-SYS network amplifier. Check: ports.', None, False)
for id in ('GX3', 'GX5', 'GX7'):
    a(id.lower(), id, f'{id} 2-channel amplifier', 'GX', 'audio', 2, [SPK(2), SPK(2, 'Speaker Out (binding post)', 'Binding post'), AIN(2), AIN(2, 'Jack In', '1/4" TRS'), AIN(2, 'RCA In', 'RCA'), AC()],
      'Two-channel PA amplifier. Check: size.', None, False)
a('core-8-flex', 'Core 8 Flex', 'Core 8 Flex Q-SYS processor', 'Q-SYS Core', 'audio', 1,
  [R('io', AN, EB, 8, 'Flex In/Out'), LAN(2, 'LAN A/B (Q-LAN, AES67, Dante)'), GPIO(16), R('io', RS, EB, 2, 'RS-232'), R('io', USB, 'USB-C', 1, 'USB-C'), R('io', USB, 'USB-B', 1, 'USB-B'), R('io', USB, 'USB-A', 4, 'USB-A'),
   R('out', PWR, EB, 1, '12 V DC Out'), AC()],
  'Audio, video and control processor, half rack width, with eight channels that can each be an input or an output, plus AES67 and software Dante. Eight of the GPIO pins are inputs and eight are outputs.',
  'QSC Core 8 Flex data sheet', True, w=6, dante=(8, 8))
a('core-nano', 'Core Nano', 'Core Nano Q-SYS processor', 'Q-SYS Core', 'audio', 1,
  [LAN(2, 'LAN A/B'), GPIO(16), R('io', RS, EB, 2, 'RS-232'), R('io', USB, 'USB-C', 1, 'USB-C'), R('io', USB, 'USB-B', 1, 'USB-B'), R('io', USB, 'USB-A', 4, 'USB-A'), AC()],
  'Network-only version of the Core 8 Flex, half rack width. Check: ports taken from the Core 8 Flex.', None, False, w=6)
a('core-110f', 'Core 110f', 'Core 110f Q-SYS processor', 'Q-SYS Core', 'audio', 1,
  [MIC(8, 'Mic/Line In', EB), AOUT(8, 'Line Out', EB), R('io', AN, EB, 8, 'Flex In/Out'), LAN(2, 'LAN A/B'), R('io', OTH, 'RJ11', 1, 'Phone Line'), GPIO(2, 'GPIO'), R('io', RS, EB, 1, 'RS-232'),
   R('io', USB, 'USB-B', 1, 'USB-B'), R('io', USB, 'USB-A', 4, 'USB-A'), R('out', PWR, EB, 1, '12 V DC Out'), AC()],
  'Audio, video and control processor with 24 analogue channels, USB and a phone line. Software Dante is an option. Check: GPIO count.', 'QSC Core 110f data sheet', True, kg=5, d=282, watts=120)
a('core-510i', 'Core 510i', 'Core 510i Q-SYS processor', 'Q-SYS Core', 'audio', 2,
  [R('io', OTH, 'Card slot', 8, 'I/O Card Bay'), LAN(2, 'LAN A/B'), LAN(1, 'Aux LAN'), R('io', GP, 'DB15', 2, 'GPIO A/B'), R('io', RS, 'DB9', 1, 'RS-232'), R('out', 'HDMI', 'HDMI', 1, 'HDMI'),
   F('io', USB, 'USB-A', 2, 'USB'), AC()], 'Large Q-SYS processor with eight card bays for analogue, AES3 or Dante cards.', 'QSC Core 510i data sheet', True)
a('core-610', 'Core 610', 'Core 610 Q-SYS processor (server)', 'Q-SYS Core', 'audio', 1,
  [LAN(2, 'LAN A/B'), LAN(2, 'Aux A/B'), LAN(1, 'iDRAC'), R('io', RS, 'DB9', 1, 'RS-232'), R('out', 'VGA', 'VGA', 1, 'VGA'), AC()], 'Q-SYS processor on a 1U server, network audio only.', 'QSC Core 610 data sheet', True, watts=450, full=True)
a('qio-ml4i', 'QIO-ML4i', 'QIO-ML4i 4-channel mic/line input expander', 'QIO', 'audio', 1, [MIC(4, 'Mic/Line In', EB), LAN(2, 'Q-LAN / PoE'), R('in', PWR, EB, 1, '24 V DC In')],
  'Quarter rack width Q-SYS input expander, PoE powered. Check: ports.', None, False, w=3)
a('qio-l4o', 'QIO-L4o', 'QIO-L4o 4-channel line output expander', 'QIO', 'audio', 1, [AOUT(4, 'Line Out', EB), LAN(2, 'Q-LAN / PoE'), R('in', PWR, EB, 1, '24 V DC In')],
  'Quarter rack width Q-SYS output expander, PoE powered. Check: ports.', None, False, w=3)

# ======================= Linea Research =======================
a = B.brand('linea.json', 'Linea Research', 'https://www.linea-research.co.uk/', 'linea-')
for id, i, ch in (('44M20', 4, 4), ('44M10', 4, 4), ('44M06', 4, 4), ('48M20', 4, 8), ('48M10', 4, 8), ('48M06', 4, 8), ('44C20', 4, 4), ('44C10', 4, 4), ('44C06', 4, 4), ('88C20', 8, 8), ('88C10', 8, 8), ('88C06', 8, 8), ('88C03', 8, 8)):
    c = 'C' in id; v = id == '44M20'
    a(id.lower(), id, f'{id} {ch}-channel amplifier with processing', 'C series' if c else 'M series', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB) if c else SPK(4, 'Speaker Out' if ch == 4 else 'Speaker Out (2 ch each)'), AIN(i, 'Analogue In', EB if c else 'XLR3F'), AESI(i // 2, 'AES In', EB if c else 'XLR3F'), LAN(1, 'Control'), GPIO(1, 'GPIO', 'Phoenix'), AC('powerCON 32 A')],
      f'{i} in, {ch}-channel {"installation" if c else "touring"} amplifier with processing; Dante is an option.' + (' Check: GPIO and mains inlet.' if v else ' Check: ports and depth taken from the 44M20.'),
      'Linea Research 44M20 data sheet' if v else None, v, kg=12.5 if v else None, d=357)
for id, i, o in (('ASC48', 4, 8), ('ASC24', 2, 4)):
    a(id.lower(), id, f'{id} system controller', 'ASC', 'audio', 1, [AIN(i, 'Analogue / AES In'), AOUT(o), LAN(1, 'Control'), F('io', USB, 'USB-B', 1, 'USB'), AC()], f'{i} in, {o} out loudspeaker controller. Check: ports.', None, False)

# ======================= RCF =======================
a = B.brand('rcf.json', 'RCF', 'https://www.rcf.it/', 'rcf-')
for id, dn in (('XPS 16K', None), ('XPS 16KD', (0, 4))):
    a(slug(id), id, f'{id} 4-channel amplifier with processing', 'XPS', 'audio', 2,
      [SPK(4), AIN(4), AESI(4), AESO(4, 'AES Link'), LAN(2, 'LAN 1/2')] + ([R('io', DAN, 'etherCON', 2, 'Dante (LAN 3/4)')] if dn else []) + [GPIO(1), AC('powerCON 32 A')],
      'Four-channel touring amplifier with processing' + (' and Dante.' if dn else '.') + ' Check: GPIO connector.', 'RCF XPS 16K data sheet', True, dante=dn)

# ======================= Bose Professional =======================
a = B.brand('bose.json', 'Bose Professional', 'https://boseprofessional.com/', 'bose-')
for id, ch in (('PM8500N', 8), ('PM8500', 8), ('PM8250N', 8), ('PM8250', 8), ('PM4500N', 4), ('PM4500', 4), ('PM4250N', 4), ('PM4250', 4)):
    n = id.endswith('N'); v = id == 'PM8500N'
    a(id.lower(), id, f'PowerMatch {id} {ch}-channel amplifier', 'PowerMatch', 'audio', 2,
      [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), R('io', OTH, 'Card slot', 1, 'Digital audio slot (Dante, AmpLink)'), R('out', GP, EB, 1, 'Fault'), F('io', USB, 'USB-B', 1, 'USB')]
      + ([LAN(1, 'Control')] if n else []) + [AC('IEC C20')],
      f'{ch}-channel configurable amplifier with processing' + (' and network control.' if n else '.') + ('' if v else ' Check: weight taken from the PM8500N.'), 'Bose PM8500N data sheet', v or id == 'PM8500', kg=12.9, d=525)
for id, i, o in (('EX-1280', 12, 8), ('EX-1280C', 12, 8), ('EX-440C', 4, 4), ('ESP-1240', 12, 4), ('ESP-880', 8, 8), ('ESP-1600', 16, 0)):
    ex = id.startswith('EX')
    p = [MIC(i, 'Mic/Line In', EB)] + ([AOUT(o, 'Line Out', EB)] if o else []) + ([DANTE(2, 'RJ45')] if ex else [R('io', OTH, 'RJ45', 1, 'AmpLink')]) + [LAN(1, 'Control'), GPIO(5), R('io', RS, EB, 1, 'RS-232')]
    if id.endswith('C'): p += [R('io', USB, 'USB-B', 1, 'USB Audio'), LAN(1, 'VoIP'), R('io', OTH, 'RJ11', 1, 'Phone Line')]
    a('cs-' + id.lower(), f'ControlSpace {id}', f'ControlSpace {id} processor', 'ControlSpace', 'audio', 1, p + [AC()], f'Installed sound processor, {i} in and {o} out' + (' with Dante (64 x 64).' if ex else '.') + ' Check: GPIO, serial and AmpLink sockets.',
      None, False, dante=(64, 64) if ex else None)

# ======================= Dynacord and Electro-Voice =======================
a = B.brand('dynacord-more.json', 'Dynacord', 'https://products.dynacord.com/', 'dyna-')
for id in ('TGX10', 'TGX20'):
    v = id == 'TGX20'
    a(id.lower(), id, f'{id} 4-channel touring amplifier', 'TGX', 'audio', 2, [SPK(4), AIN(4, 'Analogue / AES In'), LINK(4, 'Analogue / AES Link'), R('io', DAN, 'etherCON', 2, 'Dante / OMNEO (Pri/Sec)'), F('io', USB, 'USB-A', 1, 'Service'), AC('powerCON 32 A')],
      'Four-channel touring amplifier with processing, Dante and OMNEO. Two of the XLR inputs can be AES3.' + (' Check: Dante channel count.' if v else ' Check: ports, size and weight taken from the TGX20.'), 'Dynacord TGX20 product page', v, u='https://products.dynacord.com/ap/en/tgx20/', kg=18.3, d=514, dante=(8, 8))
for id, ch in (('IPX5:4', 4), ('IPX10:4', 4), ('IPX10:8', 8), ('IPX20:4', 4)):
    a(slug(id), id, f'{id} {ch}-channel installation amplifier', 'IPX', 'audio', 2, [SPK(ch, 'Speaker Out', EB), AIN(ch, 'Analogue In', EB), R('io', DAN, 'RJ45', 4, 'Dante / OMNEO'), GPIO(1), AC('powerCON 32 A' if '20' in id else 'IEC C20')],
      f'{ch}-channel installation amplifier with processing and Dante (OMNEO). Check: network sockets, GPIO and mains inlet.', None, False, dante=(8, 8))
for id, ch in (('L1300FD', 2), ('L1800FD', 2), ('L2800FD', 2), ('L3600FD', 2)):
    a(id.lower(), id, f'{id} {ch}-channel amplifier with processing', 'L series', 'audio', 2, [SPK(2), AIN(2), LINK(2), F('io', USB, 'USB-B', 1, 'USB'), AC()], 'Two-channel PA amplifier with processing. Check: ports.', None, False)
a('mxe5', 'MXE5', 'MXE5 matrix mix engine', 'MXE', 'audio', 1, [MIC(12, 'Mic/Line In', EB), AOUT(8, 'Line Out', EB), R('io', DAN, 'RJ45', 4, 'Dante / OMNEO'), GPIO(16), AC()],
  'Installed sound processor, 12 in and 8 out, with Dante 24 x 24. Check: ports.', None, False, dante=(24, 24))
B.write()
