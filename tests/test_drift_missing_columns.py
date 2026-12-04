from veriflow.data.drift import check_drift_vs_baseline


def test_requested_missing_column_fails(tmp_path):
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    a.write_text("x,y\n1,2\n3,4\n")
    b.write_text("x,y\n10,2\n30,4\n")
    r = check_drift_vs_baseline(b, a, columns=["typo"])
    assert not r["passed"] and "typo" in r["summary"]
    assert not check_drift_vs_baseline(b, a, columns=["x"])["passed"]
