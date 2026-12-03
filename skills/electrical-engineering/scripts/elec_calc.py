#!/usr/bin/env python3
"""Electrical engineering calculator for preliminary design, testing and maintenance.

All results are printed as JSON. Tables are typical IEC values for preliminary
sizing; confirm final selections against manufacturer data and the local code.
"""
import argparse
import json
import math
import sys

SQ3 = math.sqrt(3)

# ---------------------------------------------------------------- tables ----
STD_SIZES = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300]

# IEC 60364-5-52 Table B.52.12 — copper, multicore, method E (free air / tray),
# 3 loaded conductors, ambient 30 C.
AMPACITY_E = {
    "xlpe": [23, 32, 42, 54, 75, 100, 127, 158, 192, 246, 298, 346, 399, 456, 538, 621],
    "pvc": [18.5, 25, 34, 43, 60, 80, 101, 126, 153, 196, 238, 276, 319, 364, 430, 497],
}
# Aluminium approx. 0.78 x copper (sizes >= 16 mm2 only).
AL_FACTOR = 0.78

# Ambient temperature correction (in air, reference 30 C) — IEC 60364-5-52 Table B.52.14
TEMP_FACTOR = {
    "xlpe": {10: 1.15, 15: 1.12, 20: 1.08, 25: 1.04, 30: 1.00, 35: 0.96, 40: 0.91,
             45: 0.87, 50: 0.82, 55: 0.76, 60: 0.71},
    "pvc": {10: 1.22, 15: 1.17, 20: 1.12, 25: 1.06, 30: 1.00, 35: 0.94, 40: 0.87,
            45: 0.79, 50: 0.71, 55: 0.61, 60: 0.50},
}

RHO20 = {"cu": 0.017241, "al": 0.028264}  # ohm.mm2/m
ALPHA = {"cu": 0.00393, "al": 0.00403}

STD_BREAKERS = [6, 10, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 320,
                400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3200, 4000, 5000, 6300]
STD_KVA = [50, 100, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500,
           3150, 4000, 5000]
TYP_Z = {  # typical %Z, IEC 60076-5 minimums / common practice
    630: 4.0, 1250: 5.0, 2500: 6.0, 6300: 7.0,
}

STARTING = {  # multiple of FLC (typical)
    "dol": (6.0, 8.0),
    "star-delta": (2.0, 2.7),
    "soft-starter": (2.5, 4.0),
    "vfd": (1.0, 1.5),
    "autotransformer": (2.0, 4.0),
}


def interp_temp(table, t):
    keys = sorted(table)
    if t <= keys[0]:
        return table[keys[0]]
    if t >= keys[-1]:
        return table[keys[-1]]
    for a, b in zip(keys, keys[1:]):
        if a <= t <= b:
            return table[a] + (table[b] - table[a]) * (t - a) / (b - a)


def next_std(value, series):
    for s in series:
        if s >= value:
            return s
    return None


def r_per_km(size, material, temp_c):
    rho = RHO20[material] * (1 + ALPHA[material] * (temp_c - 20))
    return rho / size * 1000  # ohm/km


def vdrop_calc(current, size, length_m, voltage, pf, phases, material, x_ohm_km, temp_c):
    r = r_per_km(size, material, temp_c)
    sin = math.sqrt(max(0.0, 1 - pf ** 2))
    k = SQ3 if phases == 3 else 2
    dv = k * current * (length_m / 1000) * (r * pf + x_ohm_km * sin)
    return {
        "R_ohm_per_km": round(r, 4),
        "X_ohm_per_km": x_ohm_km,
        "voltage_drop_V": round(dv, 2),
        "voltage_drop_pct": round(dv / voltage * 100, 2),
    }


# ----------------------------------------------------------- subcommands ----
def cmd_motor(a):
    p_kw = a.kw if a.kw else a.hp * 0.746
    flc = p_kw * 1000 / ((SQ3 * a.voltage if a.phases == 3 else a.voltage) * a.eff * a.pf)
    lo, hi = STARTING[a.start]
    res = {
        "inputs": vars(a),
        "output_kW": round(p_kw, 2),
        "FLC_A": round(flc, 1),
        "starting_current_A": [round(lo * flc, 0), round(hi * flc, 0)],
        "cable_design_current_A (1.25 x FLC)": round(1.25 * flc, 1),
        "overload_relay_setting_A": round(flc * a.sf, 1),
        "notes": [],
    }
    if a.start in ("dol", "star-delta", "autotransformer"):
        res["MCCB_or_MPCB_motor_rated_A"] = next_std(flc * 1.0, STD_BREAKERS)
        res["notes"].append("Use motor-protection MCCB/MPCB (magnetic trip ~10-14 x In) or fuse aM/gM "
                            "per IEC 60947-4-1 type-2 coordination tables from the manufacturer.")
    else:
        res["supply_breaker_A"] = next_std(flc * 1.25, STD_BREAKERS)
        res["notes"].append("For VFD/soft starter, size per manufacturer's input-current and fuse table "
                            "(semiconductor fuses for soft starters where type-2 needed).")
    if a.start == "star-delta":
        res["notes"].append("Star-delta: overload relay in phase (winding) circuit set at FLC/sqrt(3) = "
                            f"{round(flc / SQ3, 1)} A; each of the 6 cables sized for FLC/sqrt(3).")
    return res


def cmd_vdrop(a):
    return {"inputs": vars(a),
            **vdrop_calc(a.current, a.size, a.length, a.voltage, a.pf, a.phases, a.material,
                         a.x, a.temp_conductor)}


def cmd_cable(a):
    kt = interp_temp(TEMP_FACTOR[a.insulation], a.ambient)
    k = kt * a.grouping
    required_tab = a.current / k
    table = AMPACITY_E[a.insulation]
    chosen = None
    for size, amp in zip(STD_SIZES, table):
        if a.material == "al":
            if size < 16:
                continue
            amp = amp * AL_FACTOR
        if amp >= required_tab:
            vd = vdrop_calc(a.current, size, a.length, a.voltage, a.pf, a.phases, a.material,
                            a.x, 90 if a.insulation == "xlpe" else 70) if a.length else None
            if vd and vd["voltage_drop_pct"] > a.vd_limit:
                continue
            chosen = {"size_mm2": size, "tabulated_A": round(amp, 1),
                      "derated_capacity_A": round(amp * k, 1), "voltage_drop": vd}
            break
    res = {"inputs": vars(a), "temp_factor": round(kt, 3), "total_derating": round(k, 3),
           "required_tabulated_A": round(required_tab, 1)}
    if chosen:
        res["selected"] = chosen
    else:
        res["selected"] = None
        res["notes"] = ["Exceeds 300 mm2 single cable: use parallel cables (re-apply grouping factor) "
                        "or busduct."]
    res["basis"] = ("IEC 60364-5-52 method E (multicore on perforated tray/free air), 3 loaded "
                    "conductors. Other methods (buried, conduit) have lower ratings — check the table.")
    return res


def cmd_transformer(a):
    i_hv = a.kva * 1000 / (SQ3 * a.hv)
    i_lv = a.kva * 1000 / (SQ3 * a.lv)
    z = a.z
    if z is None:
        z = next(v for k, v in sorted(TYP_Z.items()) if a.kva <= k) if a.kva <= 6300 else 8.0
    z_t = (z / 100) * a.lv ** 2 / (a.kva * 1000)  # ohm referred to LV
    z_s = 0.0
    if a.source_mva:
        z_s = 1.1 * a.lv ** 2 / (a.source_mva * 1e6)
    isc = 1.05 * a.lv / (SQ3 * (z_t + z_s))  # c-factor 1.05 (IEC 60909 LV max)
    return {
        "inputs": vars(a),
        "percent_Z_used": z,
        "FLC_HV_A": round(i_hv, 1),
        "FLC_LV_A": round(i_lv, 1),
        "Isc_LV_terminals_kA": round(isc / 1000, 2),
        "LV_main_ACB_A": next_std(i_lv, STD_BREAKERS),
        "breaking_capacity_min_kA": math.ceil(isc / 1000),
        "inrush_typical_A_HV": [round(8 * i_hv), round(12 * i_hv)],
        "notes": ["Isc assumes " + ("source fault level given." if a.source_mva else
                                    "infinite source (conservative)."),
                  "Motor contribution (~4-6 x motor FLC) adds to the peak fault current; include it "
                  "for switchgear rating."],
    }


def cmd_transformer_size(a):
    kva = a.load_kw / a.pf * a.diversity * (1 + a.growth)
    return {"inputs": vars(a), "required_kVA": round(kva, 1),
            "standard_kVA": next_std(kva / a.max_loading, STD_KVA)}


def cmd_pfc(a):
    t1 = math.tan(math.acos(a.pf1))
    t2 = math.tan(math.acos(a.pf2))
    q = a.kw * (t1 - t2)
    return {"inputs": vars(a), "required_kVAr": round(q, 1),
            "kVA_before": round(a.kw / a.pf1, 1), "kVA_after": round(a.kw / a.pf2, 1),
            "current_reduction_pct": round((1 - a.pf1 / a.pf2) * 100, 1),
            "notes": ["Use detuned (reactor 7% or 14%) banks where VFDs/harmonics are significant.",
                      "Fixed compensation for a single motor should not exceed ~90% of its no-load "
                      "kVAr to avoid self-excitation."]}


def cmd_genset(a):
    running = a.load_kw / a.pf
    # largest motor starting kVA (approx: kW / (eff*pf_start) * start multiple)
    mult = {"dol": 6.5, "star-delta": 2.3, "soft-starter": 3.0, "vfd": 1.3}[a.start]
    start_kva = a.largest_motor_kw / (0.9 * 0.85) * mult * 0.4  # 0.4 ~ starting pf/sub-transient
    needed = max(running / a.max_loading, (running - a.largest_motor_kw / 0.85) + start_kva)
    return {"inputs": vars(a), "running_kVA": round(running, 1),
            "largest_motor_starting_kVA_equiv": round(start_kva, 1),
            "recommended_prime_kVA_min": round(needed, 0),
            "notes": ["Rough sizing only — confirm with the manufacturer's sizing software "
                      "(transient voltage dip normally limited to 15-20%).",
                      "Check standby vs prime rating (ISO 8528-1) and site derating for altitude/"
                      "temperature."]}


def cmd_pi(a):
    pi = a.ir10 / a.ir1
    if pi < 1.0:
        cond = "dangerous"
    elif pi < 2.0:
        cond = "questionable / poor"
    elif pi < 4.0:
        cond = "good"
    else:
        cond = "very good (if >4 check for very dry/brittle insulation)"
    min_ir = {"form-wound": 100, "random-wound": 5, "pre-1970": a.kv + 1}[a.winding]
    out = {"inputs": vars(a), "PI": round(pi, 2), "PI_assessment": cond,
           "IEEE43_min_IR1_MOhm_at_40C": min_ir,
           "IR1_ok": a.ir1 >= min_ir}
    if a.ir1 > 5000:
        out["note"] = "IEEE 43: if IR1 > 5000 MOhm, PI may be ignored."
    elif pi < 2.0:
        out["note"] = "IEEE 43 recommends PI >= 2.0 (class B/F/H); dry out/clean and retest."
    return out


def cmd_thermo(a):
    d = a.delta
    if a.ref == "similar":
        bands = [(1, 3, "Possible deficiency — investigate"),
                 (4, 15, "Probable deficiency — repair as time permits"),
                 (16, 1e9, "Major discrepancy — repair immediately")]
    else:
        bands = [(1, 10, "Possible deficiency — investigate"),
                 (11, 20, "Probable deficiency — repair as time permits"),
                 (21, 40, "Deficiency — monitor until corrective measures can be taken"),
                 (41, 1e9, "Major discrepancy — repair immediately")]
    action = "No action (below threshold)"
    for lo, _hi, txt in bands:
        if d >= lo:
            action = txt
    return {"inputs": vars(a), "action": action, "basis": "NETA MTS Table 100.18",
            "note": "Measure at >= 40% load where possible; ΔT scales roughly with load squared."}


def cmd_dga(a):
    tot = a.ch4 + a.c2h4 + a.c2h2
    if tot == 0:
        return {"error": "All three gases are zero"}
    ch4, c2h4, c2h2 = (100 * x / tot for x in (a.ch4, a.c2h4, a.c2h2))
    if ch4 >= 98:
        z = ("PD", "Partial discharge")
    elif c2h2 < 4 and c2h4 < 20:
        z = ("T1", "Thermal fault < 300 C")
    elif c2h2 < 4 and c2h4 < 50:
        z = ("T2", "Thermal fault 300-700 C")
    elif c2h2 < 15 and c2h4 >= 50:
        z = ("T3", "Thermal fault > 700 C")
    elif c2h2 >= 13 and c2h4 < 23:
        z = ("D1", "Discharges of low energy (sparking)")
    elif c2h2 >= 13 and c2h4 >= 23 and (c2h4 < 40 or c2h2 >= 29):
        z = ("D2", "Discharges of high energy (arcing)")
    else:
        z = ("DT", "Mixture of thermal and electrical faults")
    return {"inputs": vars(a),
            "relative_pct": {"CH4": round(ch4, 1), "C2H4": round(c2h4, 1), "C2H2": round(c2h2, 1)},
            "zone": z[0], "diagnosis": z[1],
            "basis": "Duval Triangle 1 (IEC 60599). Apply only when gas levels/rates exceed typical "
                     "values; compare with H2, C2H6, CO, CO2 and trend over time."}


# ---------------------------------------------------------------- parser ----
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("motor", help="Motor FLC, starting, cable & protection")
    g = m.add_mutually_exclusive_group(required=True)
    g.add_argument("--kw", type=float)
    g.add_argument("--hp", type=float)
    m.add_argument("--voltage", type=float, default=400)
    m.add_argument("--phases", type=int, default=3, choices=[1, 3])
    m.add_argument("--eff", type=float, default=0.92)
    m.add_argument("--pf", type=float, default=0.85)
    m.add_argument("--sf", type=float, default=1.0, help="overload setting multiple of FLC")
    m.add_argument("--start", default="dol", choices=list(STARTING))
    m.set_defaults(fn=cmd_motor)

    v = sub.add_parser("vdrop", help="Voltage drop")
    v.add_argument("--current", type=float, required=True)
    v.add_argument("--size", type=float, required=True, help="mm2")
    v.add_argument("--length", type=float, required=True, help="one-way length, m")
    v.add_argument("--voltage", type=float, default=400)
    v.add_argument("--pf", type=float, default=0.85)
    v.add_argument("--phases", type=int, default=3, choices=[1, 3])
    v.add_argument("--material", default="cu", choices=["cu", "al"])
    v.add_argument("--x", type=float, default=0.08, help="reactance ohm/km")
    v.add_argument("--temp-conductor", type=float, default=70)
    v.set_defaults(fn=cmd_vdrop)

    c = sub.add_parser("cable", help="Cable sizing with derating + voltage drop")
    c.add_argument("--current", type=float, required=True, help="design current Ib, A")
    c.add_argument("--insulation", default="xlpe", choices=["xlpe", "pvc"])
    c.add_argument("--material", default="cu", choices=["cu", "al"])
    c.add_argument("--ambient", type=float, default=40)
    c.add_argument("--grouping", type=float, default=1.0, help="grouping factor")
    c.add_argument("--length", type=float, default=0, help="one-way length, m (0 = skip VD)")
    c.add_argument("--voltage", type=float, default=400)
    c.add_argument("--pf", type=float, default=0.85)
    c.add_argument("--phases", type=int, default=3, choices=[1, 3])
    c.add_argument("--x", type=float, default=0.08)
    c.add_argument("--vd-limit", type=float, default=5.0, help="max voltage drop %%")
    c.set_defaults(fn=cmd_cable)

    t = sub.add_parser("transformer", help="Transformer currents & LV short circuit")
    t.add_argument("--kva", type=float, required=True)
    t.add_argument("--hv", type=float, default=11000)
    t.add_argument("--lv", type=float, default=400)
    t.add_argument("--z", type=float, help="%%Z (default: typical)")
    t.add_argument("--source-mva", type=float, help="upstream fault level, MVA")
    t.set_defaults(fn=cmd_transformer)

    ts = sub.add_parser("transformer-size", help="Select transformer kVA from load")
    ts.add_argument("--load-kw", type=float, required=True)
    ts.add_argument("--pf", type=float, default=0.85)
    ts.add_argument("--diversity", type=float, default=1.0)
    ts.add_argument("--growth", type=float, default=0.2)
    ts.add_argument("--max-loading", type=float, default=0.8)
    ts.set_defaults(fn=cmd_transformer_size)

    f = sub.add_parser("pfc", help="Power factor correction")
    f.add_argument("--kw", type=float, required=True)
    f.add_argument("--pf1", type=float, required=True)
    f.add_argument("--pf2", type=float, default=0.95)
    f.set_defaults(fn=cmd_pfc)

    gs = sub.add_parser("genset", help="Rough diesel generator sizing")
    gs.add_argument("--load-kw", type=float, required=True)
    gs.add_argument("--pf", type=float, default=0.8)
    gs.add_argument("--largest-motor-kw", type=float, default=0)
    gs.add_argument("--start", default="dol", choices=["dol", "star-delta", "soft-starter", "vfd"])
    gs.add_argument("--max-loading", type=float, default=0.8)
    gs.set_defaults(fn=cmd_genset)

    pi = sub.add_parser("pi", help="Polarization index (IEEE 43)")
    pi.add_argument("--ir1", type=float, required=True, help="1-min IR, MOhm (corrected to 40 C)")
    pi.add_argument("--ir10", type=float, required=True, help="10-min IR, MOhm")
    pi.add_argument("--winding", default="form-wound",
                    choices=["form-wound", "random-wound", "pre-1970"])
    pi.add_argument("--kv", type=float, default=0.4, help="rated kV (for pre-1970 rule)")
    pi.set_defaults(fn=cmd_pi)

    th = sub.add_parser("thermo", help="Thermography severity (NETA)")
    th.add_argument("--delta", type=float, required=True, help="temperature rise, C")
    th.add_argument("--ref", default="similar", choices=["similar", "ambient"],
                    help="ΔT vs similar component or vs ambient")
    th.set_defaults(fn=cmd_thermo)

    d = sub.add_parser("dga", help="Duval triangle 1")
    d.add_argument("--ch4", type=float, required=True)
    d.add_argument("--c2h4", type=float, required=True)
    d.add_argument("--c2h2", type=float, required=True)
    d.set_defaults(fn=cmd_dga)

    a = p.parse_args(argv)
    fn = a.fn
    del a.fn
    print(json.dumps(fn(a), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
