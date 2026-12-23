# Equipment catalogue data

One JSON file per manufacturer, listed in `index.json` (a plain array of file names).
The app loads every listed file at startup and merges the entries into its built-in
catalogue. Entries a user edits in the app are saved to the database and override these.

Each file is an array of models:

| field | meaning |
|---|---|
| `id` | unique, prefixed by brand (`ross-`, `gv-`, `sony-` ...). Never reuse `bmd-`, `gen-`, `linkpi-`, `tvu-`. |
| `manufacturer`, `partNumber`, `name`, `family` | as printed by the maker; `family` groups the catalogue |
| `category` | router, switcher, recorder, converter, monitor, network, power, pdu, patch, shelf, blank, audio, computer, control, other |
| `ru`, `widthCols` | height in RU, width in twelfths of a 19" rack (12 = full width) |
| `fullDepth` | true if the unit blocks the rear of the rack |
| `verified` | true only when ports come from the maker's spec sheet or manual; false shows "check specs" |
| `source`, `productUrl`, `notes` | where the data came from; notes start any doubt with "Check:" |
| `portGroups` | `[{face: front/rear, dir: in/out/io, type, connector, count, prefix}]`; `type` is one of the app's signal types (12G-SDI, 3G-SDI, HD-SDI, HDMI, DisplayPort, Ethernet, Fibre, SFP, Reference, RS-422, USB, Power, Analog audio, AES/EBU, Dante/AES67, Other) or a descriptive one such as Timecode or MADI audio |
| `renamedPorts` | optional `{old port name: new port name}` when a port is renamed or split (for example `{"LTC Out": "LTC Out 1"}`). The app moves cables and port labels on an old name to the new one when a project opens or the catalogue updates, so placed units keep their cables. Only names the model no longer has are moved, and only onto ports it has. Keep old entries: a project may open years later |
| optional | `frontImg`/`rearImg` (`panels/<id>-F.jpg`), `frontAR`/`rearAR` (width/height), `screens {count,sizeIn,aspect}`, `boxMm {w,h}` |
| desktop units | `boxMm {w,h}` draws a desktop box (Mac mini, NUC) at real size on its shelf space; `formFactor` names its body shape (`Mac mini (2024+)`, `Mac mini (2018-2023)`, `Mac Studio`, `NUC 4x4 tall`, `NUC 4x4 slim`, `NUC Pro+ slim`) |
| rack kits | a shelf or enclosure (category `shelf`) that holds desktop units has `carrier {bays, fits}`: how many it holds and the `formFactor`s it takes (Sonnet RackMac, Penn Elcom R1498, MyElectronics NUC mounts; `tools/computers.py`) |

Card-based frames (Ultrix, openGear) list only the fixed frame ports; card I/O is added per device.
Generator scripts live in `../tools/` (e.g. `tools/ross.py`).

## Panel layout (optional)

`layout` places port groups where they really sit on the panel, so the app draws the true arrangement (its own drawing, no manufacturer image). Groups with no block keep the automatic grid.

```json
"layout": {
  "rear": [
    {"g": 1, "start": 1, "count": 72, "x0": 0.05, "y0": 0.40, "x1": 0.95, "y1": 0.60, "rows": 1, "cols": 72, "order": "row", "from": "tl", "size": 0.12}
  ],
  "front": [],
  "fixtures": [{"face": "rear", "kind": "psu", "x0": 0.88, "y0": 0.1, "x1": 0.99, "y1": 0.9, "text": "PSU 1"}]
}
```

| key | meaning |
|---|---|
| `g` | index into `portGroups` (0-based). Several blocks may share one `g` |
| `start`, `count` | optional slice of that group (1-based first port, number of ports); default is the whole group |
| `x0,y0,x1,y1` | block rectangle as fractions of the panel, origin top-left. Rear is as seen from behind the rack (no mirroring). The panel is the full 19-inch width with ears; for a part-width unit (`widthCols` < 12) it is that unit's own share of the width |
| `rows`, `cols` | grid inside the block |
| `order` | `row` fills across then down, `col` fills down then across |
| `from` | start corner: `tl`, `tr`, `bl`, `br` |
| `size` | optional connector pitch as a fraction of panel height; otherwise sized to the cell |
| `fixtures` | non-port features: `kind` psu, fan, slot or label, with `face`, a rectangle and optional `text` |

Layouts are traced from the maker's published rear-panel drawings or photos; `layoutSource` names the source.

## Power strips (PDUs)

A power strip is an entry (category `pdu`) with a `pdu` block. The app makes its ports from it: `Mains In` plus `Outlet 1` to `Outlet N`, numbered in the order of `outlets`. Leave power groups out of `portGroups` (other connectors, such as a network port, stay there). A 0U vertical strip still gives `ru: 1, widthCols: 12`; those are ignored.

```json
"pdu": {
  "mount": "v", "lengthMm": 1800, "widthMm": 56, "cordEnd": "bottom",
  "phase": 3, "volts": 400, "amps": 32, "plug": "au3p32", "cordM": 3, "metering": "metered",
  "main": {"type": "none"},
  "circuits": [{"id": "A", "phase": "L1", "type": "mcb", "amps": 16}, {"id": "B", "phase": "L2", "type": "rcbo", "amps": 16, "mA": 30}],
  "outlets": [{"type": "c13", "count": 6, "circuit": "A"}, {"type": "c19", "count": 1, "circuit": "A", "switched": false}]
}
```

| key | meaning |
|---|---|
| `mount` | `h` sits in RU positions, `v` is a 0U strip down the side of the rack (`lengthMm`, `widthMm`, `cordEnd` top/bottom) |
| `phase`, `volts`, `amps` | 1 or 3. Volts is line to neutral for single phase (230) and line to line for 3 phase (400). Amps is per phase |
| `plug` | au10, au15, au20, au32, au3p20, au3p32, au3p40, au3p50, c14, c20, cee16, cee32, cee3p16, cee3p32, schuko, uk, n515, l530, l630, l2130, hard (hardwired), other (with `plugText`) |
| `metering` | none, meter, metered, switched, outlet, switched-outlet |
| `main` | whole-strip protection before the circuits: `type`, `amps`, `mA` |
| `circuits` | the protected circuits inside the strip. `type`: none, switch, fuse, resettable (thermal / resettable fuse), mcb, rcd, rcbo. `amps` is the rating, `mA` the RCD trip current. `phase` L1/L2/L3 on 3 phase strips |
| `outlets` | groups in order: `type` au10, au15, c13, c19, c15, c13l, c19l, schuko, uk, n515, n520, other; `count`; `circuit` id; `switched` true when each outlet has its own switch |

## Jackfields (video and audio patchbays with normals)

A jackfield is an entry (category `patch`) with a `jack` block. The app makes its ports from it, in matching A and B rows:
rear `A1`..`An` (in: cable the source equipment's output here), rear `B1`..`Bn` (out: cable on to the destination's input),
and front jacks `A1 jack` (top row) and `B1 jack` (bottom row). Keep `portGroups` in step for other readers; the app ignores them.

```json
"jack": {"points": 32, "normal": "full", "type": "12G-SDI", "front": "Midsize video jack", "rear": "BNC", "perRow": 32}
```

| key | meaning |
|---|---|
| `points` | number of A/B pairs (2x32 = 32) |
| `normal` | `full` (A feeds B until a plug goes in either jack), `half` (broken only by a plug in B; a plug in A listens), `none` (not normalled) |
| `type`, `front`, `rear` | signal type, front jack and rear connector names. Audio multipins name the connector per channel, e.g. `DB25 (8 ch)` |
| `perRow` | points per row of jacks when a panel has several banks (default: all in one row up to 48) |

Older patchbays without a `jack` block are read as jackfields when they have matching rear in/out groups (video) or "full/half normal" in the name (audio). Placed jackfields keep per-point normals, patch cords and designation text on the device (`d.jf`). Generator: `tools/jackfields.py`.

## Tie-line panels, D-series panels and wall/floor boxes (feed-through)

An entry with a `thru` block is a feed-through: each hole n gives two ports, `<prefix>n front` and `<prefix>n rear` (both io), joined straight through inside the panel. Signal paths, designations and wiring notes follow a tie line through every panel and box to the equipment at the far end.

```json
"thru": {"holes": 16, "rows": 1, "prefix": "D", "insert": "", "fixed": false}
```

| key | meaning |
|---|---|
| `holes`, `rows` | number of holes and rows of holes |
| `prefix` | port name prefix (`D` for D-series holes, `CAM` for SMPTE camera fibre) |
| `insert` | default insert per hole: `bnc`, `xlr3f`, `xlr3m`, `xlr5f`, `ethercon`, `rj45`, `hdmi`, `usb`, `ocduo`, `lc`, `smpte`, `db25`, `db9`, `speakon`, `trs`, `blank`, or empty (unloaded) |
| `fixed` | true when every hole has the same insert (XLR, etherCON, SMPTE panels); false for punched D-series panels, where the insert is chosen per hole on the placed device (`d.th.ins`) |

Holes with no insert have no ports. Wall and floor boxes use category `wallbox`; when unracked, the placed box can say where it is (`d.where`). Older Canare 1U-AS "XLR-D cutout" panels are read as unloaded D panels. Generator: `tools/tiepanels.py`.

## Rack hardware and signal distribution

`rack-hardware.json` holds blank, vented and brush panels, horizontal cable managers, lacing bars, shelves, keyboard shelves and drawers (Middle Atlantic, Penn Elcom and generic templates). They use category `blank` or `shelf`. Drawing flags: `vent: true` (vent slots) and `brush: true` (brush strip). `cableMgr` says what a cable manager looks like (`dring`, `clip`, `cover`, `finger`, `lacing`); `mountDefault: "rear"` marks parts that normally go on the rear rails (lacing bars). `depthMm` is set so side views and depth checks are right.

`signal-distribution.json` holds L-band splitters (ETL Systems), time code DAs (ESE, Brainstorm, Alice), an analogue video / black burst DA (ESE), GPIO breakout panels (TSL BP-32, Evertz TR-4800E-BHP) and generic RF splitter, SDI DA, GPIO and RS-422 breakout templates. Generator: `tools/accessories.py`. CommScope Propel splice and field-term cassettes are in `commscope.json` (`tools/fibre2.py`).

## Pro audio units

Amplifiers, processors, stage racks, wireless and Dante gear come from `tools/pro_audio_amps.py`, `tools/pro_audio_mix.py` and `tools/pro_audio_dante.py` (shared helpers in `tools/pro_audio_lib.py`).

- `dante: {"tx": 32, "rx": 16}` is how many Dante channels the unit sends and receives. The app's Dante & MADI page reads it, and works the numbers out from the notes and audio ports when it is missing.
- Speaker outputs are type `Analog audio` with a `speakON NL4`, `speakON NL8`, `Euroblock`, `Phoenix` or `Binding post` connector, so an amplifier channel can be cabled to a loudspeaker end point.
- Milan and AVB ports are type `Ethernet`, with the use in the port name.
- `depthMm` is filled in wherever we found it, for side views. Where it comes from a sister model, the `Check:` note says so.
- `verified: false` means the entry was not checked against the maker's own sheet for that model, and its notes carry a `Check:` saying what to confirm. Its `source` says when it is general product knowledge only.
