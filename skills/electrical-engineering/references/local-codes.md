# Local codes & utility requirements (Arab region) — orientation only

The user's projects follow different local codes. Use this file to know *which* documents
apply and what typically differs from plain IEC — never quote a clause number from memory.
Editions and utility regulations change; tell the user to confirm against the current
edition and the project specification. If the country isn't known and it matters, ask.

| Country | Main documents (verify current edition) | Notes |
|---|---|---|
| Saudi Arabia | Saudi Building Code SBC 401 (electrical, based on IEC 60364 with NEC elements); SEC (Saudi Electricity Co.) distribution standards & connection requirements; SASO product standards; SEC/ECRA regulations | Supply voltages: legacy 127/220 V and 220/380 V at 60 Hz, transition to 230/400 V 60 Hz for new installations; MV 13.8 kV, 33 kV. 60 Hz changes motor speed/reactance-based calcs. Check SEC requirements for substation rooms and metering. |
| UAE | DEWA Regulations for Electrical Installations (Dubai); ADDC/AADC (Abu Dhabi, now TAQA distribution) Electricity Wiring Regulations; SEWA, FEWA (now Etihad WE) | 230/400 V 50 Hz; 11 kV distribution. Utility regulations specify voltage-drop limits, earthing, PF requirements (e.g. ≥ 0.9) and substation layouts — check the relevant authority. |
| Egypt | Egyptian Code for Electrical Installations in Buildings (الكود المصري لأسس تصميم وشروط تنفيذ التركيبات الكهربائية في المباني); distribution company requirements | 220/380 V 50 Hz; MV 11 kV & 22 kV. |
| Iraq | Ministry of Electricity regulations; designs commonly to IEC/BS 7671 | 230/400 V 50 Hz; 11 kV & 33 kV distribution. Frequent grid outages → generator & ATS design is central. |
| Jordan | Jordanian National Building Code (electrical installations); distribution companies JEPCO/EDCO/IDECO | 230/400 V 50 Hz; 11/33 kV. |
| Kuwait | MEW (Ministry of Electricity & Water) Regulations | 240/415 V 50 Hz; 11 kV. |
| Qatar | KAHRAMAA Regulations for Electrical Installations | 240/415 V 50 Hz; 11 kV. |
| Oman | OES (Oman Electrical Standards), MJEC/ distribution company requirements | 240/415 V 50 Hz; 11/33 kV. |
| Bahrain | EWA Regulations | 230/400 V 50 Hz; 11 kV. |
| Yemen / Syria / Libya / Sudan / Maghreb | National codes are mostly IEC-based; many projects adopt IEC 60364 or BS 7671 by specification | Check project specification. |

## What commonly differs from plain IEC

- Voltage-drop limits (some authorities: 4% total, or split 1.5% sub-mains / 2.5% finals).
- Minimum cable sizes for socket and lighting circuits, and colour codes.
- Earthing system imposed by utility (TN-S, TN-C-S or TT) and earth electrode resistance targets.
- Power-factor minimum and penalties.
- Utility substation room dimensions, access, ventilation, and approved equipment lists.
- Requirement for third-party / authority inspection and test witness before connection.
- Ambient design temperatures (often 50 °C in air for Gulf projects).

## How to use in answers

1. State the basis: "Calculated per IEC 60364-5-52; under [local code], also check [topic]."
2. If the local code is known to be stricter on a parameter (e.g. voltage drop), apply the stricter value and say so.
3. For utility-specific items (substations, metering, connection), tell the user to follow the utility's latest regulation and approved-equipment list.
