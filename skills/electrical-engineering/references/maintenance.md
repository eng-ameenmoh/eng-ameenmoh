# Maintenance & troubleshooting reference

Contents: 1 Strategy · 2 PM schedules (motors, VFDs, transformers, switchgear, MCC/panels,
cables, generators, batteries, capacitor banks) · 3 Condition monitoring (thermography, DGA,
oil quality, IR trending, vibration, MCSA, PD) · 4 Troubleshooting guides · 5 Records & KPIs

---

## 1. Strategy

- Combine time-based PM (manufacturer intervals, NFPA 70B, NETA MTS) with condition-based maintenance (thermography, DGA, vibration, IR trending) — condition data lets intervals be extended or shortened.
- Criticality ranking (A/B/C) decides frequency: A = production/safety critical (main transformer, MV switchgear, critical motors), C = run-to-failure acceptable.
- Hot, dusty and humid climates (Gulf/Iraq/Egypt) shorten intervals: dust on insulation, heat ageing, condensation at night — clean and inspect more often, check heaters and filters.
- Always trend: a single reading tells little; the change since last time is what reveals degradation.

## 2. PM schedules (typical — adjust for criticality and manufacturer)

### Motors (LV & MV)
| Interval | Task |
|---|---|
| Weekly / daily round | Noise, vibration (touch/handheld), smell, temperature, current reading |
| Monthly | Vibration measurement (ISO 20816), bearing temperature, clean cooling fins & fan cover |
| 3–6 months | Greasing per nameplate (correct grease & quantity — over-greasing overheats bearings), check terminal box, cable glands |
| Annually | IR & PI test, winding resistance, thermography of terminals, alignment check, check foundation bolts, check protection settings |
| 3–5 years / overhaul | Bearings replacement, winding clean & varnish (VPI), rotor bar test (MCSA), surge test (MV) |

### VFDs / soft starters
Monthly: clean filters, check fans & heatsink temperature. Annually: thermography, tighten terminals, check DC bus capacitors (ripple, bulging), fan replacement every 3–5 years, capacitor reforming for stored spares, back up parameters.

### Oil-filled power transformers
| Interval | Task |
|---|---|
| Daily / weekly | Oil & winding temperature, oil level, load, silica gel colour, leaks, noise |
| Monthly | Cooling fans/pumps operation, Buchholz gas check, breather oil cup |
| 6–12 months | Oil sample: DGA, BDV, moisture (and acidity, IFT, colour annually), thermography of bushings & connections |
| Annually / 2–3 years (outage) | IR & PI, TTR, winding resistance, tan δ & capacitance (bushings & windings), check protection device trips (Buchholz, PRD, WTI/OTI), OLTC inspection per operation count, clean bushings, check earthing |
| As needed | Oil filtration/regeneration when BDV/moisture/acidity poor |

### Dry-type transformers
Thermography, cleaning dust with dry air, check winding temperature sensors & fans, tighten connections, IR test, check for tracking/cracks on resin.

### MV switchgear (VCB / SF6 / RMU)
| Interval | Task |
|---|---|
| Monthly | Visual, SF6 pressure, heaters, indications, battery/charger |
| Annually | Thermography (doors closed via IR windows or before shutdown), ultrasonic/TEV partial discharge survey |
| 2–3 years (outage) | Clean & inspect, contact resistance, IR, breaker timing, vacuum integrity, lubricate mechanism, operate interlocks, secondary injection of relays, trip circuit check |

### LV switchboards, MCCs, panels
Annual thermography under load; annual or biennial outage for cleaning, torque check of busbars and terminals, breaker operation & trip test (ACB secondary injection), RCD test (quarterly test button), check fans & filters, IR test.

### Cables & terminations
Thermography of terminations annually; MV: PD/tan δ testing for critical feeders every 3–5 years; inspect trays, glands, cable trenches for water/rodents.

### Diesel generators
Weekly no-load run (or monthly on load ≥ 30–50% to avoid wet stacking), daily checks (fuel, coolant, oil, battery), 250-hour/6-month service (oil & filters), annual load-bank test, alternator IR, ATS transfer test, fuel quality test.

### Batteries & DC systems (substation)
Monthly: float voltage, electrolyte level (VLA), visual. Quarterly: individual cell voltages, internal resistance/impedance trending. Annually: capacity (discharge) test for critical systems, charger alarms.

### Capacitor banks
Quarterly: check capacitance per step (current measurement), fuses, contactors, discharge resistors, temperature/ventilation, PF controller; replace capacitors that lost > 10% capacitance.

## 3. Condition monitoring

### 3.1 Thermography (NETA MTS Table 100.18) — script `thermo`
| ΔT similar components | ΔT over ambient | Action |
|---|---|---|
| 1–3 °C | 1–10 °C | Possible deficiency — investigate |
| 4–15 °C | 11–20 °C | Probable deficiency — repair as time permits |
| — | 21–40 °C | Monitor until corrective measures can be taken |
| > 15 °C | > 40 °C | Major — repair immediately |
Scan at ≥ 40% load; correct emissivity; note load at scan time; re-scan after repair.

### 3.2 DGA — dissolved gas analysis (IEC 60599 / IEEE C57.104) — script `dga`
Key gases: H2 (PD/corona), CH4 & C2H6 (low-temp thermal), C2H4 (high-temp thermal), C2H2 (arcing — any increase is serious), CO/CO2 (paper/cellulose involvement; CO2/CO < 3 suggests paper overheating).
Use Duval Triangle 1 (CH4, C2H4, C2H2) when levels or rates of increase exceed typical values. Zones: PD, T1 < 300 °C, T2 300–700 °C, T3 > 700 °C, D1 low-energy discharge, D2 high-energy arcing, DT mixed.
Actions: resample to confirm (1 week–1 month); increase sampling frequency; with C2H2 rising or T3/D2, plan outage, check Buchholz gas, consider electrical tests (winding resistance, TTR, SFRA) to localise.

### 3.3 Oil quality (IEC 60422, in service ≤ 72.5 kV, indicative)
| Parameter | Good | Fair | Poor |
|---|---|---|---|
| BDV (kV, 2.5 mm) | > 40 | 30–40 | < 30 |
| Water (mg/kg at 20 °C) | < 20 | 20–30 | > 30 |
| Acidity (mg KOH/g) | < 0.15 | 0.15–0.20 | > 0.20 |
| IFT (mN/m) | > 28 | 22–28 | < 22 |

### 3.4 Insulation resistance trending — script `pi`
Correct to 40 °C (IR halves per ~10 °C rise for many insulations). A drop of > 50% vs previous corrected reading warrants investigation even if above minimum. PI < 2 → moisture/contamination: clean, dry (heaters, low-voltage current drying), retest.

### 3.5 Vibration (ISO 20816-3, machines > 15 kW)
Zone A new, B unrestricted operation, C limited period, D damage likely. Typical rigid-mount group 2 (15–300 kW) velocity rms: A/B 1.4, B/C 2.8, C/D 4.5 mm/s. Spectrum hints: 1× unbalance, 2× misalignment/looseness, bearing defect frequencies (BPFO/BPFI), 2× line frequency (100/120 Hz) electrical — air-gap eccentricity or stator issues.

### 3.6 Motor current signature analysis (MCSA)
Broken rotor bars: sidebands at `f (1 ± 2s)` around supply frequency; > −35 dB relative to fundamental indicates possible broken bars; eccentricity, misalignment and load issues also visible.

### 3.7 Partial discharge (MV)
TEV and ultrasonic surveys on switchgear; online PD on cables/terminations. Rising trend → plan inspection; tracking on terminations is a common cause in humid/dusty sites.

## 4. Troubleshooting guides

Always: safety first; gather the symptom history (when, after what change, how often, which conditions); check the simple things first (supply, settings, connections); prove a hypothesis with a measurement before replacing parts.

### 4.1 Motor trips on overload
| Likely cause | Evidence | Test |
|---|---|---|
| Real overload (mechanical: pump off-curve, jammed conveyor, bearing) | Current > FLC on all phases | Measure current vs FLC; check process (valve position, flow), rotate by hand |
| Voltage unbalance or low voltage | Unequal phase currents (unbalance current ≈ 6–10 × voltage unbalance %) | Measure V phase-to-phase at motor terminals under load |
| Single phasing (loose terminal, blown fuse, contactor pole) | One phase current zero/high on others, humming | Measure each phase; thermography / voltage drop across contactor poles |
| Wrong overload setting / class | Trips during start only | Compare setting vs nameplate FLC, starting time vs relay class |
| High ambient / poor cooling | Trips in afternoon/summer | Check fan, fins, panel temperature, relay ambient compensation |
| Winding fault developing | Imbalance, smell, low IR | IR & winding resistance test |

### 4.2 Motor won't start / slow start
Supply present at terminals? Control circuit (E-stop, interlocks, permissives, overload reset), contactor coil voltage, star-delta timer & contactor sequence, voltage dip during start (weak source), load too high (valve open, coupled to stuck load), VFD fault codes.

### 4.3 Earth fault / RCD / breaker tripping
IR test outgoing circuits sectionally to locate; check for moisture in junction boxes and glands (common after rain/washing); check VFD leakage currents (EMC filters) vs RCD sensitivity (use type B RCD for VFDs where required); neutral-earth connections downstream of main earth point in TN-S.

### 4.4 Transformer issues
- Buchholz alarm: collect gas sample — test gas (combustible → internal fault; air → leak/oil filling issue), DGA immediately.
- Overheating: check load (harmonics increase losses — K-factor), cooling (fans, radiators clogged), oil level, tap position, ambient.
- Noise increase: overvoltage/overfluxing (check tap & supply voltage), DC magnetisation, loose core/clamps.
- Unbalanced LV voltages: unbalanced loading, broken neutral (dangerous — high voltage on lightly loaded phases), tap changer contact problem (winding resistance per tap).

### 4.5 Breaker / switchgear issues
Breaker won't close: spring not charged, undervoltage release not energised, interlock, trip signal present (anti-pumping), closing coil. Nuisance tripping: settings vs actual load and inrush, CT saturation, harmonics, relay ageing — secondary inject.

### 4.6 Generator issues
Won't take load: AVR/governor settings, block load too large, ATS logic. Voltage dip/hunting: AVR stability, governor gain, fuel supply. Wet stacking: running long at low load — load-bank it.

## 5. Records & KPIs

- CMMS work orders with as-found/as-left values; trend sheets per asset (IR, PI, DGA, vibration, thermography).
- KPIs: MTBF, MTTR, PM compliance %, backlog, breakdown vs planned ratio, repeat failures per asset (bad actors).
- After every failure: short root-cause note (what failed, why, fix, PM change to prevent recurrence).
