# 문서 종류에 따라 역할 고르기

기존 에이전트 이름과 역할만 추려 정리했습니다. 각 행의 모든 역할을 한꺼번에 호출할 필요는 없습니다.

| 단계 | 역할 | 전달 항목 |
|---|---|---|
| 조율과 규칙 | `orchestrator-vp` · `policy-maintainer` | 작업 순서, 승인 지점, 변경한 규칙의 적용 범위 |
| 원자료와 형식 | `document-template-analyst` · `visual-style-analyst` · `brand-guideline-extractor` | 목차, 슬라이드 구조, 브랜드 표현 기준 |
| 기획 | `product-planner` · `marketing-strategist` · `content-structure-planner` | 대상 독자와 전달 목적, 문단별 근거 |
| 작성 | `business-plan-writer` · `company-intro-writer` · `report-writer` · `cardnews-planner` | 요청한 문서 유형의 초안 |
| 구현과 출력 | `dev-implementer` · `export-planner` | 자동화 코드와 출력 방식 |
| 독립 검토 | `architect-reviewer` · `dev-reviewer` · `design-reviewer` · `brand-compliance-reviewer` · `qa-tester` · `feedback-critic` | 설계, 구현, 디자인, 브랜드 일관성, 근거 오류와 수정 제안 |

## 예시 · 고객센터 월간 보고서

1. 총괄이 보고서의 독자를 운영팀으로 한정합니다.
2. 자료 분석 담당자가 상담 건수와 기준 월을 원자료에서 확인하고 근거 ID를 붙입니다.
3. 보고서 작성 담당자가 근거 ID별로 한 문장을 작성합니다.
4. QA 담당자는 숫자와 단위를, 피드백 담당자는 결론과 실제 조치의 연결을 확인합니다.
5. 수정이 끝나면 검토 결과와 보류 항목을 사용자에게 전달합니다.
