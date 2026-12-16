from screener import methanol_tpy, score_site, rank

def test_chemistry():
    # 100 Nm3/h pure methane, full uptime, perfect efficiency
    assert round(methanol_tpy(100, 1.0, uptime=1, efficiency=1)) == round(100 * 0.716 * 32.04 / 16.04 * 8.76)

def test_flags():
    r = score_site({"name": "x", "biogas_nm3_h": 300, "ch4_frac": 0.4, "h2s_ppm": 2000})
    assert "low methane: may need upgrading" in r["flags"] and "high H2S: needs cleanup before reforming" in r["flags"]

def test_too_small():
    assert "too small for one unit" in score_site({"name": "x", "biogas_nm3_h": 10, "ch4_frac": 0.6})["flags"]

def test_rank_order():
    r = rank([{"name": "small", "biogas_nm3_h": 50, "ch4_frac": 0.6}, {"name": "big", "biogas_nm3_h": 600, "ch4_frac": 0.6}])
    assert r[0]["site"] == "big"
