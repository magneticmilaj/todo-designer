# 토도 설계사 (todo-designer)

에누마 토도 상품(토도영어·토도한글·토도수학·토도원)을 아이의 연령, 학습 수준, 관심 과목, 기기 보유 여부에 따라 추천해 주는 웹 앱.

배포: Enumalabs 플랫폼 (`todo-designer.enumalabs.com`)

---

## 기술 스택

| 역할 | 선택 |
|------|------|
| 프레임워크 | Python / Streamlit |
| 추천 로직 | 규칙 기반 (Python 함수) |
| 통계 저장 | JSON 파일 (`/app/storage/stats.json`) |
| 서버 | streamlit run |

---

## 아키텍처

```
app.py              — 단일 파일 앱 (라우팅 + UI + 로직)
  PRODUCTS          — 상품 데이터 (이름·설명·플랜·커리큘럼)
  get_recommendation()  — 추천 로직 (연령·과목·기기·기간 → 상품)
  render_welcome()  — 홈 화면
  render_step1~5()  — 설문 5단계
  render_result()   — 추천 결과 + 통계 기록
  render_detail()   — 상품 상세 정보
  render_comparison() — 상품 비교 테이블
  render_admin()    — 관리자 대시보드 (통계)
Dockerfile          — Streamlit 컨테이너 빌드
requirements.txt    — streamlit>=1.35.0
```

---

## 화면 흐름

```
홈 (step 0)
  └─ 설문 5단계 (step 1~5)
       └─ 추천 결과 (step 6)
            ├─ 상품 상세 (step 7)  ←→  상품 비교 (step 8)
            └─ 처음부터
관리자 (step 9)  ← 홈에서 진입 (staff/admin 권한)
```

---

## 추천 로직

| 조건 | 추천 상품 |
|------|-----------|
| 2과목 이상 선택 또는 패드 없음 | 토도원 |
| 영어만 선택 | 토도영어 |
| 한글만 선택 | 토도한글 |
| 수학만 선택 | 토도수학 |

기간 선호에 따라 플랜(6개월/1년/18개월/2년) 자동 매칭.

---

## 데이터 저장

- 추천 완료 시 `/app/storage/stats.json` 에 기록
- 상품별·플랜별·연령대별 카운트 누적
- 재배포 후에도 `/app/storage` 는 영구 보존됨

```json
{
  "total": 42,
  "by_product": { "토도원": 28, "토도영어": 8, ... },
  "by_plan": { "1년": 20, "18개월": 12, ... },
  "by_age": { "4-5세": 15, "6-7세": 18, ... }
}
```

---

## 인증

- 로그인: Gateway가 처리 (앱에서 구현 불필요)
- 사용자 정보: `X-User-Email`, `X-User-Name` 헤더로 수신
- 관리자 확인: `X-User-Roles` 헤더에 `staff` 또는 `admin` 포함 여부
