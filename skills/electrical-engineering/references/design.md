# Design reference — industrial LV/MV, motors, transformers, substations

Contents: 1 Load schedule · 2 Cables · 3 Protection & breakers · 4 Motors · 5 Transformers ·
6 MV switchgear & substations · 7 Generators & ATS · 8 PF correction & harmonics ·
9 Earthing · 10 Design deliverables checklist

Values below are typical engineering practice for preliminary design. Final values come from
the local code, manufacturer data and, where needed, a proper study (ETAP/DIgSILENT/etc.).

---

## 1. Load schedule

- List each load: tag, description, kW, PF, efficiency, duty (continuous / intermittent / standby), starting method, feeder.
- Demand: `kVA = kW / (PF × η)`. Apply demand/diversity factors per load group (typical industrial: continuous process 0.8–1.0, workshops 0.3–0.5, HVAC 0.8–1.0, spare/standby excluded).
- Add spare capacity 20–25% for future, and keep transformer loading ≤ 80% at maximum demand in hot climates.
- Script: `transformer-size --load-kw … --diversity … --growth … --max-loading …`.

## 2. Cables

**Sizing sequence (IEC 60364-4-43 / 5-52):** `Ib ≤ In ≤ Iz`, and for non-gG devices `I2 ≤ 1.45 Iz`.
1. Design current Ib (motors: 1.25 × FLC for a single motor feeder; group: 1.25 × largest FLC + sum of others).
2. Choose installation method (E = tray/ladder in air, C = clipped direct, D1/D2 = buried in duct/direct, B = conduit/trunking).
3. Derate: `Iz = It × Ca × Cg × Ci` (ambient, grouping, thermal insulation / soil resistivity / depth).
   - Air ambient factors (XLPE, ref 30 °C): 40 °C 0.91, 45 °C 0.87, 50 °C 0.82, 55 °C 0.76.
   - Ground (XLPE, ref 20 °C): 30 °C 0.93, 35 °C 0.89, 40 °C 0.85. Soil resistivity 2.5 K·m/W common in desert sand — use the 2.5 K·m/W column.
   - Grouping on perforated trays (touching, single layer): 2 cables ~0.88, 3 ~0.82, 4 ~0.77, 6 ~0.73, 9 ~0.72 (check table B.52.20).
4. Voltage drop: typical limits (IEC 60364-5-52 Annex G): lighting 3%, other uses 5% from the origin; motors at starting ≤ 10–15% at terminals (contactor drop-out risk). Many local codes are stricter — check.
5. Short-circuit withstand: `S ≥ I·√t / k` (k = 143 Cu/XLPE, 115 Cu/PVC, 94 Al/XLPE, 76 Al/PVC).
6. Earth fault loop / disconnection time (TN: 0.4 s final circuits ≤ 32 A at 230 V, 5 s distribution).
7. PE conductor: per IEC 60364-5-54 Table 54.2 (S ≤ 16 → S; 16–35 → 16; > 35 → S/2) or adiabatic.

**MV cables:** select voltage grade U0/U (6.35/11 kV for 11 kV earthed systems; 8.7/15 for unearthed or long fault-duration systems), check screen short-circuit rating against the earth-fault current and duration, use single-core in trefoil for large sizes; bond screens (single-point or cross-bonding for long runs to limit circulating currents).

Script: `cable` (method E tables) and `vdrop`.

## 3. Protection & breakers

- Breaking capacity Icu/Ics ≥ prospective Isc at that point (script `transformer` gives LV terminal Isc).
- Selectivity: use manufacturer selectivity tables (current, time and energy-based). Rule of thumb for time-current grading: 0.25–0.4 s between numerical relays; MCCB ratio ≥ 1.6:1 for current selectivity is only a starting point.
- ACB settings (LSI/LSIG): L (Ir) ≥ Ib; S (Isd) 4–10 × Ir with tsd 0.1–0.4 s to grade with downstream; I (Ii) above max through-fault if selectivity required; G 0.2–0.4 × In.
- Earth leakage / RCD: required for socket outlets and TT systems; 30 mA for personal protection; 300 mA+ for fire protection.

## 4. Motors

**FLC:** `I = P / (√3 · V · η · PF)` — script `motor`.

**Starting methods:**

| Method | Starting current | Starting torque | When |
|---|---|---|---|
| DOL | 6–8 × FLC | 100% | Small motors, stiff network (typically ≤ 7.5–15 kW, or larger if the transformer is big) |
| Star-delta | ~2–2.7 × FLC | ~33% | Light-start loads (pumps, fans) ≤ ~150 kW; transient at changeover |
| Soft starter | 2.5–4 × FLC (set) | adjustable, reduced | Pumps (water hammer), conveyors |
| VFD | ~1–1.5 × FLC | up to 150% | Speed control, energy saving, heavy starts on weak supplies |
| Autotransformer | 2–4 × FLC | 40–80% | Large LV/MV motors, weak supply |

**Voltage dip check (quick):** `ΔV% ≈ (Starting kVA / (Transformer kVA / Z_pu + Starting kVA)) × 100`. Keep < 15% at the motor and < 10% at busbars feeding sensitive loads; if exceeded, change starting method or source.

**Protection (IEC 60947-4-1, IEC 60255):**
- LV: MPCB/motor-rated MCCB (magnetic only) + contactor + thermal/electronic overload class 10 (normal) or 20/30 (heavy/long starts); type-2 coordination from manufacturer tables.
- Overload set at FLC × service factor (star-delta: FLC/√3 if relay in the winding circuit).
- Add PTC thermistor relays for VFD-fed, frequent-start or hot-ambient motors.
- MV motors (numerical relay): 49 thermal, 50/51 overcurrent, 50N/51N earth fault, 46 negative sequence/unbalance, 48/51LR locked rotor / stall, 66 starts per hour, 27 undervoltage, 87M differential for ≥ ~2 MW, RTD/38 bearing temperature.
- Locked-rotor safe stall time must exceed starting time with margin (from motor datasheet; hot vs cold).

**VFD notes:** use input reactor or DC choke (≥ 3%), consider active front end / 12-/18-pulse for large drives (IEEE 519 THD limits), shielded symmetrical VFD cable, output dV/dt or sine filter for long cables (> 50–100 m depending on drive), insulated bearing or shaft-grounding ring for large motors, derate for altitude and ambient > 40 °C.

**MCC design:** form of separation (IEC 61439-2: Form 3b/4b for industrial), withdrawable vs fixed units, rated short-time withstand Icw (e.g. 50 kA 1 s), IP rating (IP42 indoor; IP54 for dusty plants), tropicalisation and heaters for humidity, ventilation sized for VFD losses (~2–3% of drive kW).

## 5. Transformers (IEC 60076)

- Ratings: standard kVA 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150…; vector group typically Dyn11 for distribution (neutral on LV for TN systems).
- %Z typical: ≤ 630 kVA 4%, 800–2500 kVA 5–6%, larger 6–10%. Higher Z → lower fault level but greater voltage regulation.
- Currents & fault level: script `transformer`. `Isc_LV ≈ FLC / Z_pu` (infinite source).
- Oil (ONAN/ONAF) vs dry type (cast resin, AN/AF): dry type for indoor/fire-sensitive areas; oil type needs bund/oil pit (110% oil volume), fire separation, and fire-protection per local authority.
- Hot climates: IEC 60076-2 assumes 40 °C max/30 °C monthly/20 °C yearly average ambient — for Gulf sites specify actual ambient (e.g. 50 °C) so the manufacturer derates/redesigns, or derate ≈ 1% per °C above.
- Tap changer: off-circuit ±2 × 2.5% common; OLTC for large/variable supply.
- Protection: HV side — fuse-switch (≤ ~1600 kVA RMU) or VCB + relay (50/51, 50N/51N, restricted earth fault 64REF, differential 87T ≥ ~5 MVA). Transformer devices: Buchholz (oil, conservator type), sudden pressure/PRD, oil temperature (WTI/OTI alarm & trip), hermetic DGPT2 for sealed units; dry type: PT100 per winding with alarm/trip.
- Inrush 8–12 × FLC for ~0.1 s — HV relay instantaneous must be above it (or use 2nd harmonic restraint).
- Parallel operation: same vector group, ratio, %Z within ±10%, same tap.

## 6. MV switchgear & substations

- Ratings to specify: Ur (12/17.5/24/36 kV), Ir busbar, Ik & tk (e.g. 25 kA 3 s / 1 s), Ip, IAC classification (IAC AFLR 25 kA 1 s), LSC2B, IP, insulation (air/SF6/solid/vacuum).
- RMU for secondary distribution: 2 cable switches + 1 transformer feeder (fuse or VCB); check utility (local authority) type-approval list.
- Substation layout: clearances for withdrawal and maintenance (typ. ≥ 1.0–1.5 m front, 0.8 m rear for rear-access), cable trench depth, separate transformer room ventilation (calculate losses), oil pit, fire rated walls/doors (2 h typical), lighting & emergency lighting, earthing grid, auxiliary DC system (battery + charger 110 V DC typical, sized for tripping/closing & 2–4 h autonomy), interlocks (key interlocks between HV switch, transformer door and LV ACB).
- Instrument transformers: CT class 5P10/5P20 for protection, 0.5/0.2S for metering; burden ≥ connected VA; CT knee-point check for differential (PX class).
- Earthing of MV system: solid, resistance (limit to e.g. 300–1000 A), or isolated — affects relay settings and cable voltage grade.

## 7. Generators & ATS

- Rough sizing: script `genset`. Final sizing by manufacturer software (motor starting, voltage/frequency dip, non-linear loads — oversize alternator for VFD/UPS loads).
- Ratings per ISO 8528: Standby (ESP), Prime (PRP), Continuous (COP). Derate for altitude and ambient > 40 °C (e.g. 2–4% per 5 °C above 40, per manufacturer).
- ATS: 4-pole if neutral switching needed (TN-S with separate earthing or to avoid neutral current paths); open-transition with mechanical & electrical interlocks; in parallel with mains → synchronising panel + utility approval + protection (32 reverse power, 27/59, 81, 78 vector shift/ROCOF).
- Generator protection: 50/51V, 32, 40 loss of excitation, 46, 59/27, 81, 64 stator earth fault, 87G for large sets.
- Neutral earthing of the generator vs transformer — be consistent with the system earthing design.

## 8. Power-factor correction & harmonics

- Capacitor kVAr: `Q = P (tan φ1 − tan φ2)` — script `pfc`. Target typically 0.92–0.95 (check utility penalty threshold).
- Automatic bank with steps (e.g. 6–12 steps) and PF controller; contactors rated for capacitor duty or thyristor switching for fast loads.
- Harmonics: if non-linear load > ~15–20% of transformer kVA, use detuned banks (7% → 189 Hz at 50 Hz, 14% → 134 Hz). Check resonance: `h_r ≈ √(S_sc / Q_c)`.
- Harmonic limits: IEEE 519 or IEC 61000-3-x / local utility rules. Active harmonic filters for VFD-heavy plants.
- Individual motor compensation: ≤ 90% of motor no-load kVAr, connect after the overload relay (reduce overload setting accordingly) or before it.

## 9. Earthing & lightning

- System earthing (TN-S/TN-C-S/TT/IT) decides protective measures — confirm with local utility.
- Substation earth grid: IEEE 80 — step & touch voltages for the actual earth-fault current and clearing time; grid resistance typical target ≤ 1 Ω for substations (local codes often specify).
- LV installations: main earthing terminal, equipotential bonding of extraneous metal (pipes, structures), electrode resistance targets often ≤ 5 Ω or per local code; separate clean earth only if bonded to main earth (avoid isolated earths).
- Lightning protection: IEC 62305 risk assessment → LPL class, air terminals, down conductors, earth termination; SPDs Type 1 at main board (if LPS present), Type 2 at sub-boards, Type 3 near sensitive equipment.

## 10. Design deliverables checklist

- Design basis report (code, voltages, ambient, earthing system, fault levels, assumptions)
- Load schedule & demand calculation
- Single line diagram (SLD) with ratings, cable sizes, CT/VT, relays
- Cable schedule & sizing calculations (current, VD, SC withstand)
- Short-circuit & protection coordination study (time-current curves)
- Transformer/generator sizing
- Earthing & lightning calculations and layout
- Lighting calculations (lux levels per EN 12464-1 or local)
- Panel schedules / MCC & switchgear specifications & data sheets
- Layouts: substation, cable routing, trays, earthing
- Bill of quantities and specifications
