import json

from veriflow.data.loader import load_dataset


def test_json_dict_prefers_record_list(tmp_path):
    p = tmp_path / "d.json"
    p.write_text(json.dumps({"tags": ["a", "b"], "rows": [{"x": 1}, {"x": 2}]}))
    df = load_dataset(p)
    assert list(df.columns) == ["x"] and len(df) == 2
