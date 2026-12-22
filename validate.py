"""Recompute aggregate checks independently, without importing report code."""
import csv
import json
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / "aggregates" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def validate():
    fire = rows("fire")
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    plot = json.JSONDecoder().raw_decode(html.split("const DB = ")[1])[0]["rows"]
    names = {(r["sido"], r["sgg"]): r for r in plot}
    assert len(names) == len(plot) == len(fire) == 229
    assert set(names) == {(r["시도"], r["시군구"]) for r in fire}
    assert sum(int(r["주거화재_건수"]) for r in fire) == 52830
    weights = {"z_발생률": 25, "z_치명률": 30, "z_고령": 25, "z_골든": 20}
    for r in fire:
        score = sum(w * float(r[k]) for k, w in weights.items())
        rendered = names[r["시도"], r["시군구"]]
        assert isclose(score, float(r["위험스코어"]), abs_tol=1e-6)
        assert abs(score - rendered["score"]) <= 0.051
        assert int(r["주거화재_건수"]) == rendered["fires"]
    bands = rows("delivery")
    assert sum(int(r["주문수"]) for r in bands) == 33555
    for r in bands:
        base = int(r["주문수"]) - int(r["취소"])
        assert base == int(r["완료"]) + int(r["지연"])
        assert abs(100 * int(r["지연"]) / base - float(r["지연율_pct"])) < .006
    coverage = rows("coverage")
    assert next(int(r["상위성분수"]) for r in coverage if float(r["커버리지"]) >= .8) == 52
    for r in coverage:
        assert abs(int(r["커버된쌍"]) / 1229 - float(r["커버리지"])) < .00006
    countries = rows("sejong")
    for r in countries:
        assert int(float(r["s2025"]) - float(r["s2021"])) == int(r["절대증가"])
    print("검증 완료", len(fire), "개 시군구,", len(bands), "개 시간대,", len(countries), "개 국가 행")


if __name__ == "__main__":
    validate()
