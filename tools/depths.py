#!/usr/bin/env python3
"""Adds makers' depths (depthMm, front rails to the back of the unit) to entries that have none, with the page they came from (depthSrc).
Run any time, after the generators: python3 tools/depths.py [folder of brand JSON files]. It only fills gaps, never changes a depth that is there,
and puts the two lines in as text so nothing else in a file moves. Then run tools/manifest.py.

depthSrc matters: the app keeps the cable lengths of jobs already started as they were for a depth that has one (see "Unit depths" in Cable lengths),
so every depth added to an entry that is already published must carry it.

Depths are the data sheet's own figure. Where a sheet gives one figure for a whole family it is used for each model in it. A maker's sheet hosted by
a reseller counts; a reseller's own guess does not."""
import glob, json, os, re, sys

# maker: {page: [(part number pattern, mm), ...]}
DEPTHS = {
    'AJA Video Systems': {
        'https://www.markertek.com/Attachments/Specifications/AJAVIDEO/KUMO 3232-12G-Specifications.pdf': [(r'^KUMO 3232-12G$', 39)],
        'https://www.fullcompass.com/common/files/47414-KUMO646412GSpecSheet.pdf': [(r'^KUMO 6464-12G$', 39)],
        'https://www.aja.com/products/og-x-fr/spec-sheet.pdf': [(r'^OG-X-FR', 427)],
    },
    'Allen & Heath': {
        'https://www.allen-heath.com/content/uploads/2023/07/Weights-Measures-dLIVE-DM64.pdf': [(r'^dLive DM64$', 313)],
        'https://www.allen-heath.com/content/uploads/2023/06/AHM-64-Weights-and-Measures.pdf': [(r'^AHM-64$', 364)],
    },
    'APC (Schneider Electric)': {
        'https://cdn.shopify.com/s/files/1/2027/7283/files/smt3000rmi2uc.pdf': [(r'^SMT3000RMI2UC$', 683)],
    },
    'Arista Networks': {
        'https://www.arista.com/assets/data/pdf/Datasheets/CCS-720XP-Datasheet.pdf': [(r'^CCS-720XP-(48Y6|24Y6|48ZC2)$', 318), (r'^CCS-720XP-24ZY4$', 375), (r'^CCS-720XP-96ZC2$', 405)],
        'https://www.arista.com/assets/data/pdf/Datasheets/7280R3-Data-Sheet_jp.pdf': [(r'^DCS-7280DR3-24$', 574), (r'^DCS-7280CR3-32[PD]4$', 558), (r'^DCS-7280CR3-36S$', 472), (r'^DCS-7280CR3-96$', 761), (r'^DCS-7280SR3-48YC8$', 467), (r'^DCS-7280[ST]R3-40Y?C6$', 469)],
    },
    'ATEN': {
        'https://www.aten.com/global/en/products/kvm/lcd-kvm-switches/kl1516a/': [(r'^KL1516A[MN]$', 701)],
        'https://www.aten.com/global/en/products/kvm/cat-5-kvm-switches/kh1516a/': [(r'^KH1516A$', 164)],
        'https://www.aten.com/global/en/products/kvm/lcd-kvm-switches--consoles/cl5716/': [(r'^CL5716N$', 689)],
    },
    'Blackmagic Design': {
        'https://www.thomannmusic.com/blackmagic_design_atem_1_m_e_constellation_4k.htm': [(r'^ATEM 1 M/E Constellation 4K$', 226)],
        'https://www.thomannmusic.com/blackmagic_design_videohub_20x20_12g.htm': [(r'^Blackmagic Videohub 20x20 12G$', 236)],
        'https://www.thomannmusic.com/blackmagic_design_videohub_40x40_12g.htm': [(r'^Blackmagic Videohub 40x40 12G$', 238)],
        'https://www.thomannmusic.com/blackmagic_design_smartview_4k_g3.htm': [(r'^SmartView 4K G3$', 70)],
        'https://www.syntex.cz/media/document/6816/smart-videohub-12x12-technicka-specifikacia.pdf': [(r'^Smart Videohub 12x12$', 152)],
        'https://www.thomannmusic.com/blackmagic_design_atem_4_m_e_constellation_4k.htm': [(r'^ATEM 4 M/E Constellation 4K$', 337)],
        'https://www.thomannmusic.com/blackmagic_design_hyperdeck_studio_hd_plus.htm': [(r'^HyperDeck Studio HD Plus$', 177)],
        'https://www.adorama.com/bmhyprdstm4k.html': [(r'^HyperDeck Studio 4K Pro$', 236)],
        'https://www.thomannmusic.com/blackmagic_design_atem_2_m_e_constellation_hd.htm': [(r'^ATEM 2 M/E Constellation HD$', 182)],
        'https://www.thomannmusic.com/blackmagic_design_atem_4_m_e_constellation_hd.htm': [(r'^ATEM 4 M/E Constellation HD$', 231)],
    },
    'Cisco': {
        'https://cisco.com/c/en/us/products/collateral/switches/catalyst-9200-series-switches/nb-06-cat9200-ser-data-sheet-cte-en.html': [(r'^C9200L-(24|48)[TP]-4[GX]$', 329), (r'^C9200L-48PXG-4X$', 391)],
        'https://cdn11.bigcommerce.com/s-e692hdujm7/content/yst-media/7488/c9300-datesheet.pdf': [(r'^C9300-(24|48)[TPU]$', 409), (r'^C9300-24UX$', 434), (r'^C9300-48UXM$', 485), (r'^C9300L-(24|48)[TP]-4[GX]$', 409)],
        'https://www.cisco.com/c/en/us/products/collateral/switches/nexus-9000-series-switches/datasheet-c78-744052.html': [(r'^N9K-C93180YC-FX3$', 496), (r'^N9K-C93108TC-FX3$', 455), (r'^N9K-C93108TC-FX3P$', 459), (r'^N9K-C9348GC-FX3$', 499)],
        'https://www.cisco.com/c/en/us/products/collateral/switches/business-350-series-managed-switches/datasheet-c78-744156.html': [(r'^CBS350-24T-4G$', 240), (r'^CBS350-48P-4G$', 350)],
        'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-1300-series-switches/nb-06-cat1300-ser-data-sheet-cte-en.html': [(r'^C1300-24T-4G$', 240), (r'^C1300-48P-4X$', 350)],
        'https://bxin.cisco.com/c/en/us/products/collateral/switches/catalyst-1000-series-switches/nb-06-cat1k-ser-switch-ds-cte-en.html': [(r'^C1000-24T-4G-L$', 240), (r'^C1000-48P-4G-L$', 350)],
        'https://cisco.com/c/en_in/products/collateral/switches/catalyst-2960-x-series-switches/datasheet_c78-728232.html': [(r'^WS-C2960X-(24|48)TS-L$', 279), (r'^WS-C2960X-(24PS|48FPS)-L$', 368)],
    },
    'Clear-Com': {
        'https://clearcom.com/DownloadCenter/datasheets/V-Series/V-Series_IrisX_Datasheet.pdf': [(r'^VI-PNL-12[LRP]-X4$', 117), (r'^VI-PNL-24[RP]-X4$', 117), (r'^VI-PNL-32L-X4$', 115), (r'^VI-EXP-12R$', 108), (r'^VI-EXP-16L$', 110), (r'^VI-EXP-12P$', 105)],
        'https://clearcom.com/Product/eclipse-hx-delta?Id=1957': [(r'^Eclipse HX-Delta$', 445)],
    },
    'Dell': {
        'https://www.delltechnologies.com/asset/en-us/products/servers/technical-support/poweredge-r660-technical-guide.pdf': [(r'^PowerEdge R660$', 787)],
        'https://cdn.shopify.com/s/files/1/0248/8539/5502/files/poweredge-r750-technical-guide.pdf': [(r'^PowerEdge R750$', 736)],
        'https://cdn.shopify.com/s/files/1/0248/8539/5502/files/poweredge-r650-technical-guide.pdf': [(r'^PowerEdge R650$', 787)],
        'https://coloradosos.gov/pubs/elections/VotingSystems/DVS-DemocracySuite517/documentation/DellPoweredgeR640TechGuide.pdf': [(r'^PowerEdge R640$', 773)],
        'https://www.delltechnologies.com/asset/en-hk/products/networking/technical-support/dell-powerswitch-n3248te-on-spec-sheet.pdf': [(r'^N3248TE-ON$', 430)],
    },
    'Eaton': {
        'https://www.eaton.com/sg/en-us/catalog/backup-power-ups-surge-it-power-distribution/eaton-5px-g2-emea.html': [(r'^5PX1500IRT2UG2$', 448), (r'^5PX(2200|3000)IRT2U(AU)?G2$', 603)],
        'https://images.eaton.com/au/en-gb/catalog/backup-power-ups-surge-it-power-distribution/eaton-9px-ups.html': [(r'^9PX(1000|1500)IRT2U$', 450), (r'^9PX(2200|3000)IRT2U$', 605), (r'^9PX(2200|3000)IRT3U$', 485), (r'^9PXEBM48RT2U$', 450), (r'^9PXEBM72RT2U$', 605), (r'^9PXEBM72RT3U$', 485), (r'^9PXEBM180$', 685), (r'^9PXEBM240$', 680), (r'^9PX6Ki$', 685), (r'^9PX11KiPM$', 700)],
    },
    'Evertz': {
        'https://evertz.com/products/570FR': [(r'^570FR$', 450)],
        'https://www.manualslib.com/manual/3326713/Evertz-7800.html?page=7': [(r'^7800FR$', 368), (r'^7800FR-QT$', 400)],
    },
    'EVS': {
        'https://evs.com/sites/default/files/2022-12/XT-VIA%20datasheet%20-%20dec%202022.pdf': [(r'^XT-VIA$', 689)],
    },
    'Extron': {
        'https://chel.muzmart.com/files/store/127660/dxp_hd_4k_plus_series_d3_032818.pdf': [(r'^DXP (44|84|88) HD 4K PLUS$', 241)],
    },
    'F5': {
        'https://techdocs.f5.com/en-us/hw-platforms/platform-guide-i5000i7000i10000i11000-series/title--platform-specifications.html': [(r'^BIG-IP i(56|58|76|78|106|108|116|118)[02]0(-DF)?$', 777)],
    },
    'Fortinet': {
        'https://cdn.blueally.com/avfirewalls/datasheets/fortiswitch/fortiswitch_secure_access_series_new.pdf': [(r'^FS-5(24|48)D$', 351)],
    },
    'Grass Valley': {
        'https://www.grassvalley.com/media/ty0lalp5/gvb-1-0337d-en-ds_densite_3plusfr4.pdf': [(r'^DENSITE-3\+FR4$', 302)],
        'https://gvcmsumb.grassvalley.com/media/ahdffsum/densite-_3-fr1_ds-pub-3-0013b-en.pdf': [(r'^DENSITE-3\+FR1$', 286)],
        'https://gvcmsumb.grassvalley.com/media/0yefqhpj/densite-_3_ds-pub-3-0011b-en.pdf': [(r'^DENSITE-3$', 286)],
        'https://www.grassvalley.com/wp-content/uploads/2025/01/K-Frame_Switchers_DS-PUB-3-0572E-EN.pdf': [(r'^K-Frame SXP$', 604), (r'^K-Frame CXP$', 632), (r'^K-Frame VXP$', 616), (r'^K-Frame SXP power frame$', 584)],
    },
    'HPE': {
        'https://www.racksolutions.com/news/blog/hpe-proliant-dl380-gen10-specs-and-rack-compatibility/': [(r'^ProLiant DL380 Gen10$', 730)],
    },
    'HPE Aruba Networking': {
        'https://cdn11.bigcommerce.com/s-e692hdujm7/content/yst-media/8813/hpe-aruba-jl665a-datasheet.pdf': [(r'^JL(658|659|660|661|662|663|664|665|666|667|668)A$', 385)],
        'https://cdn11.bigcommerce.com/s-e692hdujm7/content/yst-media/6989/hpe-aruba-networking-2930f-switch-series-a00137057enw.pdf': [(r'^JL(253|259)A$', 200), (r'^JL(254|260)A$', 246), (r'^JL(255|256|261|262)A$', 304)],
    },
    'IHSE': {
        'https://www.scene-double.co.uk/downloads/draco-tera-flex-datasheet-175.pdf': [(r'^K480-(C|F|CX|FX)\d+(F\d+|FX\d+|G)?(-[24]RU)?$', 449)],
        'https://www.eps-dc.com/wp-content/uploads/2020/06/EPS_KVM_Draco_Tera_Enterprise_KVM_Matrixswitche_Datenblatt.pdf': [(r'^K480-0(48|80)-R1$', 230), (r'^K480-(152|160|288)-R1$', 330), (r'^K480-576S?-R1$', 435)],
        'https://www.scene-double.co.uk/downloads/draco-vario-modular-chassis-121.pdf': [(r'^474-BODY[24](R|N|DC-\d+)?( \+ .*)?$', 147), (r'^474-BODY6R', 147), (r'^474-BODY6(BP|BPF|BPF-S|BP-SNMP|DC-\d+)$', 250), (r'^474-BODY21/4U', 462)],
    },
    'Juniper Networks': {
        'https://www.juniper.net/us/en/products/switches/ex-series/ex4400-ethernet-switch/ex4400-ethernet-switch-specs.html': [(r'^EX4400-', 399)],
        'https://www.juniper.net/us/en/products-services/switching/ex-series/ex3400/specs/': [(r'^EX3400-', 350)],
        'https://www.juniper.net/us/en/products/switches/qfx-series/qfx5120-data-center-switches/specs.html': [(r'^QFX5120-48[YT]$', 520), (r'^QFX5120-32C$', 515)],
    },
    'Leader': {
        'https://www.leader.co.jp/uploads/2025/04/spec_lv5600w_7600w_e.pdf': [(r'^LV5600W$', 298), (r'^LV7600W$', 300)],
        'https://www.leader.co.jp/uploads/2022/03/ca_digest-catalog-vol_3_e_3.pdf': [(r'^LV5900A$', 360), (r'^LT4448$', 400)],
    },
    'MikroTik': {
        'https://mikrotik.com/products/compare/CSS326-24G-2SplusRM+CRS326-24G-2SplusRM': [(r'^C[RS]S326-24G-2S\+RM$', 144)],
        'https://mikrotik.com/products/compare/CRS326-24Splus2QplusRM%2BCRS326-4Cplus20Gplus2QplusRM': [(r'^CRS326-24S\+2Q\+RM$', 200)],
        'https://mikrotik.com/product/crs354_48g_4splus2qplusrm': [(r'^CRS354-48G-4S\+2Q\+RM$', 297)],
    },
    'NETGEAR': {
        'https://www.procom-me.com/wp-content/uploads/2024/03/M4350_Datasheet.pdf': [(r'^(GSM4328|GSM4352|MSM4352|XSM4328CV|XSM4328FV|XSM4340CV|XSM4340V|XSM4340FV|VSM4320C|XSM4344C|XSM4316|XSM4324)$', 400)],
        'https://storage.mtender.gov.md/get/902cd9b7-a995-44e7-8eb5-fd445e9235e4-1770728825897': [(r'^GSM4212PX?$', 200), (r'^(GSM4212UX|GSM4230P)$', 257), (r'^(GSM4230UP|GSM4230PX|GSM4248P|GSM4248PX)$', 400), (r'^GSM4248UX$', 350), (r'^MSM4214X$', 100), (r'^XSM4216F$', 200)],
    },
    'Riedel': {
        'https://www.riedel.net/fileadmin/user_upload/800-downloads/06.0-Manuals-Intercom/Artist_Installation-Guide_v6_1.pdf': [(r'^Artist-(32|64|128)$', 380)],
        'https://www.riedel.net/fileadmin/user_upload/800-downloads/02-Brochures/EN/1200_Series_Brochure_EN.pdf': [(r'^(RSP-1232HL|RSP-1216HL|ESP-1216HL)$', 138)],
    },
    'Ross Video': {
        'https://www.rossvideo.com/infrastructure/routing-systems/ultrix/specifications/': [(r'^ULTRIX-(NS-FR1|NS-FR2|FR5)$', 201), (r'^Ultrix 30RU frame', 429)],
        'https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Product%20Matrix/2024_7-9_Carbonite_FINAL.pdf': [(r'^Graphite$', 592), (r'^Carbonite Ultra$', 254), (r'^Carbonite Ultra 60$', 445)],
        'https://www.aja.com/products/og-x-fr/spec-sheet.pdf': [(r'^OGX-FR-', 427)],
    },
    'RTS': {
        'https://products.rtsintercoms.com/r/odin': [(r'^ODIN$', 364)],
        'https://products.rtsintercoms.com/na/en/kp-5032': [(r'^KP-5032$', 99)],
        'https://products.rtsintercoms.com/na/en/kp-4016/': [(r'^KP-4016$', 99)],
        'https://www.fullcompass.com/common/files/13743-ZEUSIIITechnicalDataSheet.pdf': [(r'^Zeus III( LE\+)?$', 381)],
    },
    'Synology': {
        'https://synology.com/en-us/products/compare/RS1221+/RS3621RPxs/RS3621xs+/RS4021xs+': [(r'^RS1221(RP)?\+$', 307), (r'^RS4021xs\+$', 657)],
    },
    'Tektronix': {
        'https://www.markertek.com/Attachments/Specifications/Tektronix/WFM5200-Specifications.pdf': [(r'^WFM5200$', 140)],
        'https://www.markertek.com/Attachments/Specifications/Tektronix/WFM7200-3G-Specifications.pdf': [(r'^WFM7200$', 464)],
    },
    'Ubiquiti': {
        'https://techspecs.ui.com/unifi/switching/usw-pro-max-48-poe': [(r'^USW-Pro-Max-48-PoE$', 400)],
        'https://techspecs.ui.com/unifi/switching/usw-pro-24-poe': [(r'^USW-Pro-24-PoE$', 285)],
    },
    'Vertiv': {
        'https://www.vertiv.com/49e967/globalassets/products/critical-power/uninterruptible-power-supplies-ups/liebert-gxt5-750va-to-3kva-brochure.pdf': [(r'^GXT5-(750|1000)IRT2UXL$', 400), (r'^GXT5-(1500|2000)IRT2UXL$', 470), (r'^GXT5-3000IRT2UXL$', 540)],
    },
    'Wohler': {
        'https://wohler.com/wp-content/uploads/2021/08/iAM-AUDIO-1_PLUS_d.pdf': [(r'^iAM-AUDIO-1-PLUS$', 140)],
        'https://wohler.com/wp-content/uploads/2021/08/iAM-AUDIO-2-PLUS_d.pdf': [(r'^iAM-AUDIO-2-PLUS$', 140)],
        'https://wohler.com/product/amp1a-plus': [(r'^AMP1A-PLUS$', 254)],
    },
}


def find(maker, part):
    for page, rows in DEPTHS.get(maker, {}).items():
        for rx, mm in rows:
            if re.search(rx, part or ''): return mm, page


def builtin(f):  # the same for Blackmagic's models built into the app page: python3 tools/depths.py app/index.html
    s = open(f, encoding='utf8').read(); n = 0
    def one(k):
        nonlocal n
        t = k.group(0)
        if '"depthMm"' in t: return t
        hit = find(json.loads('"' + re.search(r'"manufacturer":"([^"]*)"', t).group(1) + '"'), json.loads('"' + re.search(r'"partNumber":"((?:[^"\\\\]|\\\\.)*)"', t).group(1) + '"'))
        if not hit: return t
        n += 1; return re.sub(r'"fullDepth":(true|false),', lambda q: q.group(0) + f'"depthMm":{hit[0]},"depthSrc":{json.dumps(hit[1])},', t, count=1)
    i = s.index('const BMD_CATALOGUE = ['); j = s.index('\n];', i)
    s2 = s[:i] + re.sub(r'^  \{"id":.*$', one, s[i:j], flags=re.M) + s[j:]
    if n: open(f, 'w', encoding='utf8').write(s2)
    print(n, 'built-in depths added')


def main(folder):
    n = 0; used = set()
    for f in sorted(glob.glob(os.path.join(folder, '*.json'))):
        t = t0 = open(f, encoding='utf8').read(); j = json.loads(t)
        if not isinstance(j, list): continue
        for m in j:
            if not isinstance(m, dict) or not m.get('id'): continue
            if m.get('depth_mm') and not m.get('depthMm'):  # an old spelling
                t = t.replace(f'"depth_mm": {m["depth_mm"]}', f'"depthMm": {m["depth_mm"]},\n  "depthSrc": {json.dumps(m.get("source") or "data sheet", ensure_ascii=False)}', 1); n += 1; continue
            hit = find(m.get('manufacturer'), m.get('partNumber'))
            if not hit: continue
            used.add((m['manufacturer'], hit[1]))
            if m.get('depthMm') or m.get('card') or m.get('endpoint') or m.get('dongle') or isinstance(m.get('boxMm'), dict) and m['boxMm'].get('d'): continue
            i = t.index(f'"id": {json.dumps(m["id"], ensure_ascii=False)}'); k = re.compile(r'"fullDepth": (true|false),').search(t, i); e = t.find('"id": ', i + 5)
            if not k or (e > 0 and k.start() > e): print('no fullDepth line:', m['id']); continue
            sep = re.match(r'\s*', t[k.end():]).group(0)
            t = t[:k.end()] + f'{sep}"depthMm": {hit[0]},{sep}"depthSrc": {json.dumps(hit[1])},' + t[k.end():]; n += 1
        if t != t0: json.loads(t); open(f, 'w', encoding='utf8').write(t); print(os.path.basename(f))
    for maker, pages in DEPTHS.items():
        for page in pages:
            if (maker, page) not in used: print('nothing here matches (built into the app, or a typing slip)', maker, page)
    print(n, 'depths added')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1].endswith('.html'): sys.exit(builtin(sys.argv[1]))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'catalogue'))
