# Engineering follow-up: Electrical Rotary R5 (13.11.2026)

**Date:** 2026-11-13
**Source of truth:** `data/Actuator/Electrical Actuator/Electrical Actuator Rotory Data Sheet Structure - R5 13.11.2026.xlsx`
**Previous file kept:** `Electrical Actuator Rotory Data Sheet Structure - 09.12.2025.xlsx` (not loaded; newest-wins on `Electrical Actuator Rotory`)

Same 24-column `Electrical Actuator` sheet. 96 data rows → **175** (169 distinct codes). 33 models added (H-series QM/EA, `/L2` limit-switch variants, SD-TORK, KE002). No models dropped. Every previous code is still present.

## App change

Model + Voltage is no longer unique (26 colliding groups — GP IP 56 vs Weatherproof for the same model/voltage). Cascade is now **Model / Voltage / Enclosure** (col 13). Variant (col 18, ONF / potentiometer / LSB L2) stays in the detail table; the Model suffix already encodes it.

## Fixed from 2026-06-02

| Code | Was (collision) | R5 |
| --- | --- | --- |
| `E021GN01` | EA-21/D **and** EA-21/E @ 110 VAC 50 Hz | EA-21/D only |
| `E021GN02` | missing | EA-21/E @ 110 VAC 50 Hz |
| `E021GJ01` | EA-21/D **and** EA-21/E @ 24 VAC 50 Hz | EA-21/D only |
| `E021GJ02` | EA-21/E @ 24 VAC 50 Hz (one of two GJ01 rows) | EA-21/E, unique |
| `E021GX02` | missing (EA-21/E @ 110 VAC 60 Hz) | present |

## Still in the source

**H-series prefix collisions.** Logic EA reuses a 4-character stem for 200 vs 2000 Nm (and 300/3000, 4000/6000), so six codes each name two different models:

| Shared code | Row A | Row B |
| --- | --- | --- |
| `E20HHR01` / `E20HHK01` | QM-200H/D (200 N·m) | QM-2000H/D (2000 N·m) |
| `E30HHR01` / `E30HHK01` | QM-300H/D (300 N·m) | QM-3000H/D (3000 N·m) |
| `E40HHR01` / `E40HHK01` | QM-4000H/D (4000 N·m) | QM-6000H/D (6000 N·m) |

The picker still resolves the right row because Model is the first cascade field. The displayed **Code** is the same for both products. Engineering needs distinct stems (e.g. `E2KH` for 2000 N·m).

**Enclosure spelling.** Source uses both `Weatherproof IP65` and `Weatherproof IP 65` (same for IP67). Shown as written; not merged.

**Certification on overlapping SKUs** changed `None` → `N.A` (General Purpose rows).
