# Installation, testing & commissioning reference

Contents: 1 Safety before testing · 2 Installation checks · 3 Test tables (cables, motors,
transformers, switchgear, protection, earthing, LV installations, generators) · 4 Energisation
sequence · 5 Documentation

Acceptance values are typical (NETA ATS, IEC, IEEE, manufacturer). The project specification,
manufacturer manual or local authority value always overrides these — say which one you used.

---

## 1. Safety before testing

- Permit-to-work, LOTO, prove dead with a tested detector (test → measure → retest), apply portable earths on MV.
- Barricade test area for IR, hipot/VLF and injection tests; notify others on the remote cable end.
- Discharge after DC tests for at least 4× the test duration (or via discharge stick) — long cables and large windings hold dangerous charge.
- Disconnect electronics (VFDs, relays, SPDs, meters, capacitors) before IR tests.
- Never open a CT secondary under load; short it first.

## 2. Installation checks (visual & mechanical)

- Equipment matches approved drawings/datasheets (rating plates, IP, IK, IAC).
- Anchoring, levelling, clearances, ventilation openings clear.
- Cables: bending radius (typ. 12× OD for XLPE single-core MV, 8–10× multicore LV), glands correct type (armour clamped & earthed), segregation (power/control/instrument), tray fill and fixing, sealing of penetrations (fire stopping), labelling at both ends.
- Terminations: torque per manufacturer (record values), lugs crimped with correct die, MV terminations per kit instructions with stress control, phase identification.
- Earthing: all frames, trays, armour, screens and doors bonded; main earth bar connections; test links accessible.
- Transformers: oil level, breather silica gel colour, no leaks, Buchholz vented, tap position as required, WTI/OTI calibrated, neutral earthing.
- Switchgear: interlocks, racking, shutters, bus joint torque, SF6 gas pressure, heaters, spring charging.

## 3. Test tables

### 3.1 Cables

| Test | Instrument | Criterion (typical) |
|---|---|---|
| Continuity / phase identification | Multimeter / phase tester | Correct phasing end-to-end |
| IR LV cable (1 min) | 500 V DC (≤ 500 V systems) / 1 kV | ≥ 1 MΩ per IEC 60364-6 minimum; good practice ≥ 100 MΩ for new cables |
| IR MV cable | 5 kV DC (10 kV for 33 kV) | Per NETA/manufacturer; new XLPE typically > 1000 MΩ |
| Sheath (oversheath) test | 5–10 kV DC between screen & earth for 1 min | No breakdown (IEC 60502-2 / 60229) |
| VLF withstand MV (XLPE) | VLF 0.1 Hz, 3 U0, 15–60 min | No breakdown (IEEE 400.2 / IEC 60502-2) — DC hipot is not recommended on aged XLPE |
| Partial discharge / tan δ (optional) | VLF-TD / PD | Trend / manufacturer limits |

### 3.2 Motors

| Test | Criterion |
|---|---|
| IR winding to earth (500 V for < 1 kV; 2.5–5 kV for MV) | IEEE 43: ≥ 5 MΩ random-wound, ≥ 100 MΩ form-wound (corrected to 40 °C) |
| Polarization index (10/1 min) | ≥ 2.0 (class B/F/H) — script `pi` |
| Winding resistance (phase-to-phase) | Imbalance ≤ 2% (≤ 1% preferred) |
| Rotation direction | Bump test with load uncoupled |
| No-load run | Current balanced (≤ 10% unbalance at no load), no abnormal noise, vibration per ISO 10816/20816, bearing temp stable |
| Load run | Current ≤ FLC, voltage unbalance ≤ 1–2%, record V, I, kW, PF |
| VFD | Parameter set (motor nameplate data, ramps, limits), autotune, protections verified, harmonics measured if required |

### 3.3 Power transformers

| Test | Criterion (typical) |
|---|---|
| IR windings HV–E, LV–E, HV–LV (5 kV / 1 kV) | Compare with FAT; PI ≥ 1.5–2 for oil-filled |
| Turns ratio (TTR) all taps | Within ±0.5% of nameplate |
| Vector group / phase displacement | Matches nameplate (e.g. Dyn11) |
| Winding resistance all taps | Phase difference ≤ 2–3%; compare with FAT (temperature corrected) |
| Magnetising (excitation) current | Two similar high outer phases, centre lower; compare with FAT |
| Oil BDV (IEC 60156, 2.5 mm gap) | New oil after filling ≥ 60 kV (≤ 72.5 kV class, IEC 60422); in service good > 40 kV, poor < 30 kV — check spec |
| Oil moisture, DGA baseline | Moisture < 10–15 ppm new; take baseline DGA before energising and 24 h / 1 month after |
| Tan δ / capacitance (larger units) | ≤ 0.5% at 20 °C typical new |
| SFRA (large units) | Baseline for future comparison |
| Protection devices | Buchholz alarm/trip (air & oil surge), PRD, WTI/OTI contacts, fans, OLTC |
| Earthing of tank & neutral | Connected; neutral CT polarity checked |

### 3.4 Switchgear (LV & MV)

| Test | Criterion |
|---|---|
| IR busbars phase–phase & phase–earth | MV: > 1000 MΩ at 5 kV typical; LV: > 100 MΩ at 1 kV |
| Contact resistance (DLRO 100 A+) | Per manufacturer, e.g. VCB pole < 40–60 µΩ; equal between poles |
| Power-frequency withstand (MV, after installation) | 80% of factory test value for 1 min (IEC 62271-200) |
| Breaker timing & travel (MV) | Open/close times per manufacturer; pole spread ≤ 2–3 ms |
| Vacuum bottle integrity (VCB) | Withstand test across open contacts per manufacturer |
| SF6 gas pressure / leak | Above alarm level |
| Interlocks & mechanical operation | All functional; manual & electrical close/open, spring charging motor |
| Functional/control circuit | Trip circuit supervision, remote/local, indications, SCADA signals |

### 3.5 Protection & instrument transformers

| Test | Criterion |
|---|---|
| CT ratio, polarity, IR, winding resistance, knee-point (PX) / excitation curve | Ratio within class; knee-point ≥ required |
| CT secondary loop resistance / burden | Within rated burden |
| VT ratio & polarity, fuse checks | Within class |
| Secondary injection of relays (all elements) | Pickup within ±5%, timing within curve tolerance |
| Primary injection (CT-to-relay path, REF/87 stability) | Stable for through-fault, operates for internal |
| Trip test end-to-end | Relay trips the breaker; alarms to SCADA |
| Settings | As per approved coordination study — record "as-left" |

### 3.6 Earthing

| Test | Criterion |
|---|---|
| Electrode / grid resistance (fall-of-potential 61.8% / clamp meter) | Per design/local code (e.g. ≤ 1 Ω substation, ≤ 5 Ω general) |
| Continuity of bonding conductors | Low resistance (e.g. < 0.1–0.2 Ω) |
| Step & touch (large substations) | Within IEEE 80 calculated limits |

### 3.7 LV installations (IEC 60364-6)

Sequence: continuity of protective conductors → IR (500 V DC, ≥ 1 MΩ) → polarity → earth fault loop impedance Zs (≤ max for device per table, i.e. Zs × Ia ≤ U0) → RCD tests (trip at IΔn ≤ 300 ms for general type, ≤ 40 ms at 5 IΔn) → prospective fault current → phase sequence → functional tests → voltage drop (if required).

### 3.8 Generators & ATS

IR of alternator (PI), no-load voltage/frequency, load bank test (e.g. 25/50/75/100/110% steps, record V, f, temperatures, oil pressure), block load step acceptance (voltage dip & recovery), protection functions, ATS transfer/retransfer timing, synchronising checks, battery & charger, fuel system & day tank, exhaust & ventilation.

## 4. Energisation sequence (typical substation)

1. All pre-commissioning tests passed and signed; protection settings applied & tested.
2. Remove temporary earths, test equipment and tools; walkdown with checklist; area cleared & barricaded.
3. Confirm interlocks, DC auxiliary supply, trip circuits healthy, relay healthy.
4. Energise MV incoming → check voltages & phase sequence on VTs.
5. Energise transformer from HV breaker (no load) → listen/observe, check Buchholz, inrush did not trip; soak 12–24 h if specified.
6. Close LV ACB → check voltages, phase rotation, neutral-earth voltage.
7. Energise outgoing feeders one by one; check phase sequence at each board.
8. Load gradually; measure currents, temperatures; thermography after 2–4 weeks under load.
9. Post-energisation DGA (transformer) at 24 h and 1 month.

## 5. Documentation

- Inspection & Test Plan (ITP) with hold/witness points
- Test sheets per equipment (as-found/as-left, instrument serial & calibration date, ambient temp & humidity)
- Punch list (category A: before energisation; B: before handover; C: minor)
- As-built drawings, relay settings record, O&M manuals, spare parts list, training records
- Energisation certificate and handover certificate
