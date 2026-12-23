> 통합 위치: `data-analysis-studio/learning/ai-blog`. 별도 안내가 없는 실행 명령은 이 폴더에서 실행합니다. 원래 공개 저장소 `ai-learning-blog`의 자료를 옮겼습니다.

# AI Learning Blog · 공부한 내용을 설명하는 연습

[네이버 블로그에서 읽기](https://blog.naver.com/study_611) · [인터랙티브 수업 11편](https://yeongjinjoo.github.io/data-analysis-studio/learning/) · [편집 검토 과정](blog_manager/roles.md)

2025년에는 CRM, 운영관리, IT 서비스 관리처럼 수업에서 배운 내용을 정리했습니다. 2026년에는 비전공자가 AI의 원리를 스스로 설명해 볼 수 있도록 **익숙한 상황 → 원리와 용어 → 도해 → 확인 문제** 순서로 입문 시리즈를 만들었습니다.

## 관심사별로 시작하기

- **데이터 분석과 QA** · [정밀도와 재현율](https://blog.naver.com/study_611/224383692326)을 읽고 [은행 고객 반응 분석](https://github.com/yeongjinjoo/machine-learning-portfolio)에서 정확도 90.8%와 재현율 34.2%가 동시에 나온 이유를 확인해 보세요.
- **이미지 생성** · 오토인코더와 VAE에서는 몽타주 비유를 공유합니다. 압축한 정보를 하나의 점으로 표현할 때와 분포로 표현할 때의 차이를 비교할 수 있습니다.
- **언어 모델** · 앞 장의 메모를 읽는 RNN에서 출발해, 필요한 부분을 다시 보는 어텐션과 여러 기준을 동시에 적용하는 멀티헤드 어텐션으로 이어집니다.

<!-- archive -->
## 네이버 블로그 · 전체 17편

[네이버 블로그](https://blog.naver.com/study_611) · [도해와 퀴즈로 읽는 AI 수업](https://yeongjinjoo.github.io/data-analysis-studio/learning/)

원문 제목과 발행일은 네이버 기준입니다. 각 주제 안에서는 먼저 쓴 글부터 읽을 수 있습니다.

### 신경망과 학습 · 4편

- **[AI 작동 원리 쉽게, 인공신경망 기초 (AI 입문 1편)](https://blog.naver.com/study_611/224343577277)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/01.html)<br>
  2026-07-11 · 경기 기록에 서로 다른 배점을 주는 전력분석관을 예로 들어 가중치와 예측 오차를 설명합니다.
- **[딥러닝 원리 쉽게, 다층 퍼셉트론 (AI 입문 2편)](https://blog.naver.com/study_611/224375504050)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/02.html)<br>
  2026-08-11 · 하나의 퍼셉트론으로 풀기 어려운 문제를 여러 층과 비선형 함수로 해결하는 과정을 따라갑니다.
- **[머신러닝 쉽게, 지도학습 비지도학습 (AI 입문 3편) (ADsP 대비)](https://blog.naver.com/study_611/224380368016)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/03.html)<br>
  2026-08-16 · 데이터의 형태와 정답 유무에 따라 지도학습·비지도학습·강화학습을 구분합니다.
- **[정밀도 재현율 차이, 오차행렬 쉽게 (AI 입문 4편) (ADsP 대비)](https://blog.naver.com/study_611/224383692326)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/04.html)<br>
  2026-08-19 · 오차행렬을 읽고, 잘못 잡은 사례와 놓친 사례 중 어떤 오류가 더 중요한지 비교합니다.

### 생성형 AI와 이미지 · 4편

- **[생성형 가장 근본 AI 원리, 오토인코더 쉽게 (AI 입문 5편)](https://blog.naver.com/study_611/224383704665)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/05.html)<br>
  2026-08-19 · 몽타주를 그리는 과정에 빗대어 입력을 압축했다가 복원하면서 어떤 특징을 남기는지 살펴봅니다.
- **[AI가 얼굴 만드는 원리, VAE 쉽게 (AI 입문 6편)](https://blog.naver.com/study_611/224386080469)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/06.html)<br>
  2026-08-21 · 얼굴을 한 점 대신 범위로 표현하는 비유로 잠재공간과 샘플링의 의미를 풉니다.
- **[딥페이크 원리, GAN 쉽게 (AI 입문 7편)](https://blog.naver.com/study_611/224390733752)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/07.html)<br>
  2026-08-26 · 위조지폐를 만드는 사람과 감별하는 사람을 통해 생성자와 판별자가 함께 학습하는 원리를 설명합니다.
- **[합성곱 신경망 쉽게, DCGAN CycleGAN (AI 입문 8편)](https://blog.naver.com/study_611/224404051265)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/08.html)<br>
  2026-09-07 · 생성 조건을 지정하는 cGAN, 합성곱을 쓰는 DCGAN, 짝이 없는 이미지 간 변환을 배우는 CycleGAN을 비교합니다.

### 언어 모델과 어텐션 · 3편

- **[순환신경망 RNN 쉽게, seq2seq 장기의존성 (AI 입문 9편)](https://blog.naver.com/study_611/224405198962)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/09.html)<br>
  2026-09-08 · 앞 장의 메모를 다시 읽는 비유로 RNN의 기억 방식과 긴 문장에서 나타나는 한계를 살펴봅니다.
- **[문제를 풀 때마다 오픈북을 다시 펴는 AI어텐션과 트랜스포머(Transformer)(AI 입문 10편)](https://blog.naver.com/study_611/224527122759)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/10.html)<br>
  2026-12-22 · 오픈북 시험과 형광펜을 예로 들어 어텐션 가중치, 위치 정보, 트랜스포머의 구조를 연결합니다.
- **[도서관에서 책 찾듯이 문장을 읽는 AI셀프 어텐션과 멀티헤드 어텐션(AI입문 11편)-마무리](https://blog.naver.com/study_611/224527140520)** · [도해와 퀴즈](https://yeongjinjoo.github.io/data-analysis-studio/learning/11.html)<br>
  2026-12-22 · 도서관에서 책을 찾는 과정으로 쿼리·키·값을 구분하고 여러 헤드가 서로 다른 관계를 읽는 방식을 설명합니다.

### AI와 철학 · 1편

- **[［AI와 철학적 대화］ 전원이 꺼지면 멈추는 두 존재: 원자에서 시작해 '행성급 컴퓨터'의 끝까지](https://blog.naver.com/study_611/224525058628)**<br>
  2026-12-21 · 원자의 움직임에서 출발해 인간의 사고와 AI의 계산, 창의성과 유한성에 관한 질문을 이어 갑니다.

### 경영과 IT 서비스 · 4편

- **[CRM과 고객분석](https://blog.naver.com/study_611/223899425155)**<br>
  2025-06-14 · 백화점 운영자의 시선에서 고객 관계 관리가 등장한 배경과 CRM 전략을 정리합니다.
- **[운영관리(Operations Management)](https://blog.naver.com/study_611/223901456228)**<br>
  2025-06-16 · 수요와 공급의 균형을 중심으로 린 운영, 재고, 공급망, 품질관리와 수요 예측을 연결합니다.
- **[경영학원론](https://blog.naver.com/study_611/223902681176)**<br>
  2025-06-17 · 조직 설계와 동기부여, 생산과 마케팅을 경영 활동의 흐름에 따라 정리합니다.
- **[IT 서비스 관리](https://blog.naver.com/study_611/223903627703)**<br>
  2025-06-18 · IT 서비스의 수명주기를 짚고 설계한 서비스를 운영 환경으로 옮기는 전환과 지속적 개선을 살펴봅니다.

### 블로그 이야기 · 1편

- **[블로그 시작](https://blog.naver.com/study_611/223899424091)**<br>
  2025-06-14 · 공부한 내용을 글로 남기기 시작한 계기를 소개합니다.

<!-- /archive -->

## 글을 쓰는 과정과 평가하는 과정을 분리했습니다

학습 노트에서 먼저 핵심 문장을 정합니다. 비유가 원리를 왜곡하는지 확인하고, 같은 용어는 시리즈 전체에서 동일하게 씁니다. 직접 작성·검토한 원고를 기준으로 별도 작업 공간인 **Blog Manager**에서 아래 역할을 나눴습니다.

| 역할 | 확인하는 것 | 남기는 결과 |
|---|---|---|
| keyword-coach | 독자가 쓰는 표현과 검색 수요 | 후보 키워드와 선정 근거 |
| post-doctor | 제목과 내용의 일치, 처음 막히는 문장 | 수정 위치와 대안 문장 |
| growth-monitor | 주간 유입과 검색 순위의 차이 | 다음 편에서 시험할 가설 |

검토자는 원고를 읽고 제안만 남깁니다. 수정과 발행은 직접 결정합니다. 공개판에는 개인 계정의 통계 원본과 강의 PDF, 필기 사진을 싣지 않았습니다.

## 바뀐 판단

처음에는 ‘A와 B의 차이’처럼 비교하는 검색어가 더 잘 노출될 것으로 생각했습니다. 세 쌍을 대조하니 비교형이 앞선 경우는 한 쌍뿐이었습니다. 제목을 일괄 변경하는 대신 검색 수요와 실제 유입을 구분해 보기로 했습니다.

## 목록 관리

공개 RSS에서 글 번호, 제목, 발행일과 분류를 확인합니다. 같은 글의 수정은 기존 항목에 반영합니다. 새 글은 제목과 카테고리로 분류하며, 분류하기 어려운 글은 ‘새 주제’에 넣습니다. 요약과 수업 연결은 본문을 읽고 별도로 작성합니다.

RSS에 노출되는 기간이 지나도 기록이 남도록 이전 항목을 보관합니다. 발행 후 삭제하거나 비공개로 바꾼 글은 [목록 데이터](posts.json)에서도 직접 제외해야 합니다.

## 실행

저장소를 내려받아 루트의 `docs/learning/index.html`을 브라우저에서 엽니다. 별도 서버 없이 도해, 요약 열기와 퀴즈를 사용할 수 있습니다. 11편은 제작한 학습 페이지 수입니다.

---

[전체 포트폴리오](https://github.com/yeongjinjoo)
