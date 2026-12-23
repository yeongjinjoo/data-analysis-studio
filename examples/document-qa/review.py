"""A small deterministic check at the handoff between writer and reviewer."""
import json
from pathlib import Path
import re


def review(packet):
    errors = []
    if not packet.get("audience") or not packet.get("purpose"):
        errors.append("문서 독자와 목적을 지정하세요.")
    if not packet.get("writer") or not packet.get("reviewer") or packet["writer"] == packet["reviewer"]:
        errors.append("작성자와 검토자를 분리하세요.")
    facts = packet["facts"]
    if not packet["draft"]:
        errors.append("본문이 비어 있습니다.")
    for n, row in enumerate(packet["draft"], 1):
        source = facts.get(row["source"])
        if not source:
            errors.append(f"{n}행 출처 없음")
            continue
        for value in re.findall(r"\d+(?:[,.]\d+)*\s*(?:%|건|분|개|명|원)?", row["text"]):
            if value.strip() not in {v.strip() for v in re.findall(r"\d+(?:[,.]\d+)*\s*(?:%|건|분|개|명|원)?", source)}:
                errors.append(f"{n}행 숫자 또는 단위 재확인")
    return errors


if __name__ == "__main__":
    packet = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf8"))
    initial = review(packet)
    assert initial == ["1행 숫자 또는 단위 재확인"]
    print("수정 요청", initial)
    packet["draft"][0]["text"] = "이번 달 상담 24건을 분류했습니다."
    assert review(packet) == []
    print("형식 검사 통과 · 담당자의 의미 검토 대기")
