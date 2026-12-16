"""Rough screen of biogas sites for a small biogas-to-methanol unit.

ROUGH ESTIMATE ONLY. Uses textbook chemistry: methane at 0 C, 1 atm weighs about
0.716 kg/Nm3, and the ideal route CH4 -> CH3OH turns 16 kg of methane into 32 kg of
methanol. Real plants lose carbon; we apply an assumed overall efficiency."""

CH4_KG_PER_NM3 = 0.716
MEOH_PER_CH4_KG = 32.04 / 16.04
HOURS_PER_YEAR = 8760


def methanol_tpy(biogas_nm3_h, ch4_frac, uptime=0.9, efficiency=0.65):
    ch4_kg_h = biogas_nm3_h * ch4_frac * CH4_KG_PER_NM3
    return ch4_kg_h * MEOH_PER_CH4_KG * efficiency * HOURS_PER_YEAR * uptime / 1000


def score_site(s, unit_min_tpy=500, unit_max_tpy=5000, meoh_price=450):
    tpy = methanol_tpy(s["biogas_nm3_h"], s["ch4_frac"], s.get("uptime", 0.9))
    flags = []
    if s["ch4_frac"] < 0.45:
        flags.append("low methane: may need upgrading")
    if s.get("h2s_ppm", 0) > 1000:
        flags.append("high H2S: needs cleanup before reforming")
    if s.get("current_use") == "grid_power_contract":
        flags.append("gas already under a power contract")
    fits = unit_min_tpy <= tpy <= unit_max_tpy
    if tpy < unit_min_tpy:
        flags.append("too small for one unit")
    if tpy > unit_max_tpy:
        flags.append("larger than one unit: multiple units")
    score = max(0.0, (min(tpy, unit_max_tpy) / unit_max_tpy) * 100 - 15 * len([f for f in flags if "multiple" not in f]))
    return {"site": s["name"], "methanol_tpy": round(tpy), "revenue_usd_y": round(tpy * meoh_price, -3),
            "fits_unit": fits or tpy > unit_max_tpy, "flags": flags, "score": round(score, 1)}


def rank(sites, **kw):
    return sorted((score_site(s, **kw) for s in sites), key=lambda r: -r["score"])
