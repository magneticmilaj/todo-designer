import json
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="토도 설계사",
    page_icon="🌟",
    layout="centered",
)

st.markdown("""
<style>
    .stApp { background-color: #FFF9F0; }
    div[data-testid="stVerticalBlock"] { gap: 0.5rem; }

    /* 질문 카드 */
    .question-box {
        background: white;
        border-radius: 20px;
        padding: 2rem 2rem 1.5rem 2rem;
        box-shadow: 0 4px 16px rgba(0,0,0,0.08);
        margin-bottom: 1rem;
    }
    .question-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #2D2D2D;
        margin-bottom: 0.3rem;
    }
    .question-sub {
        font-size: 0.9rem;
        color: #888;
        margin-bottom: 1.2rem;
    }
    .step-badge {
        display: inline-block;
        background: #FF6B35;
        color: white;
        border-radius: 20px;
        padding: 0.15rem 0.75rem;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 0.6rem;
    }

    /* 추천 카드 */
    .rec-card {
        background: linear-gradient(135deg, #FF6B35 0%, #FF8C5A 100%);
        border-radius: 20px;
        padding: 2rem;
        color: white;
        margin-bottom: 1rem;
    }
    .rec-card h2 { color: white; margin: 0 0 0.5rem 0; font-size: 1.6rem; }
    .rec-card p { color: rgba(255,255,255,0.9); margin: 0; font-size: 1rem; }

    .plan-card {
        background: white;
        border: 2px solid #FF6B35;
        border-radius: 16px;
        padding: 1.2rem 1.5rem;
        margin: 0.4rem 0;
    }
    .plan-card h4 { margin: 0 0 0.3rem 0; color: #FF6B35; font-size: 1rem; }
    .plan-card p { margin: 0; color: #555; font-size: 0.9rem; }

    .alt-card {
        background: #F8F8F8;
        border-radius: 16px;
        padding: 1.2rem 1.5rem;
        margin: 0.4rem 0;
    }
    .alt-card h4 { margin: 0 0 0.3rem 0; color: #666; font-size: 0.95rem; }
    .alt-card p { margin: 0; color: #888; font-size: 0.85rem; }

    /* 진행 바 */
    .progress-label {
        font-size: 0.8rem;
        color: #aaa;
        text-align: right;
        margin-bottom: 0.3rem;
    }

    /* 상세 페이지 */
    .detail-section {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .curriculum-item {
        padding: 0.4rem 0;
        border-bottom: 1px solid #F0F0F0;
        color: #444;
        font-size: 0.95rem;
    }

    /* 비교 테이블 */
    .compare-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }
    .compare-table th {
        background: #FF6B35;
        color: white;
        padding: 0.7rem 0.5rem;
        text-align: center;
        font-weight: 700;
    }
    .compare-table td {
        padding: 0.6rem 0.5rem;
        text-align: center;
        border-bottom: 1px solid #F0F0F0;
        color: #444;
    }
    .compare-table tr:nth-child(even) td { background: #FFF9F5; }
    .compare-row-label { font-weight: 600; color: #666; text-align: left !important; }

    /* 버튼 스타일 오버라이드 */
    .stButton > button {
        border-radius: 12px;
        border: 2px solid #E0E0E0;
        background: white;
        color: #2D2D2D;
        font-size: 0.95rem;
        padding: 0.6rem 1rem;
        width: 100%;
        transition: all 0.15s;
    }
    .stButton > button:hover {
        border-color: #FF6B35;
        color: #FF6B35;
        background: #FFF3EF;
    }
    /* 선택된 버튼 (active) - class 넣기 어려우므로 primary로 구분 */
    .stButton > button[kind="primary"] {
        background: #FF6B35;
        border-color: #FF6B35;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ── 상품 정보 ──────────────────────────────────────────────────────────────
PRODUCTS = {
    "토도영어": {
        "emoji": "🇺🇸",
        "desc": "파닉스부터 회화까지, 영어의 첫걸음",
        "plans": [("6개월", "적당한 기간으로 체험"), ("1년", "꾸준한 학습으로 실력 향상")],
        "subjects": ["영어"],
        "device_included": False,
        "age_range": "2세 ~ 8세",
        "price_hint": "월 2만원대부터",
        "curriculum": [
            "Level 1: 알파벳 인식 & 파닉스 기초",
            "Level 2: 단어 & 간단한 문장 익히기",
            "Level 3: 생활 회화 & 스토리 이해",
            "Level 4: 읽기 심화 & 표현 확장",
        ],
    },
    "토도한글": {
        "emoji": "🇰🇷",
        "desc": "자음·모음부터 읽기·쓰기까지, 한글 완성",
        "plans": [("6개월", "집중 학습"), ("1년", "탄탄한 기초 완성")],
        "subjects": ["한글"],
        "device_included": False,
        "age_range": "2세 ~ 7세",
        "price_hint": "월 2만원대부터",
        "curriculum": [
            "Step 1: 자음·모음 인식 & 발음",
            "Step 2: 기초 받침 & 낱말 읽기",
            "Step 3: 짧은 문장 읽기 & 쓰기",
            "Step 4: 받아쓰기 & 문장 완성",
        ],
    },
    "토도수학": {
        "emoji": "🔢",
        "desc": "수 개념부터 연산까지, 수학이 재미있어져요",
        "plans": [("1년", "체계적인 수학 기초 완성")],
        "subjects": ["수학"],
        "device_included": False,
        "age_range": "3세 ~ 8세",
        "price_hint": "월 2만원대부터",
        "curriculum": [
            "Unit 1: 수 세기 & 수 감각",
            "Unit 2: 덧셈·뺄셈 기초",
            "Unit 3: 두 자리 수 연산",
            "Unit 4: 도형·측정·패턴",
        ],
    },
    "토도원": {
        "emoji": "⭐",
        "desc": "영어 + 한글 + 수학 올인원 + 전용 패드 포함",
        "plans": [
            ("1년", "올인원 학습 시작"),
            ("18개월", "더 깊이 있는 학습"),
            ("2년", "완전한 학습 커리큘럼 완성"),
        ],
        "subjects": ["영어", "한글", "수학"],
        "device_included": True,
        "age_range": "2세 ~ 8세",
        "price_hint": "월 4만원대부터 (패드 포함)",
        "curriculum": [
            "영어 Level 1~4: 파닉스 → 회화까지",
            "한글 Step 1~4: 자모음 → 문장 쓰기까지",
            "수학 Unit 1~4: 수 감각 → 연산까지",
            "전용 패드로 언제 어디서나 학습",
            "3과목 통합 학습 리포트 제공",
        ],
    },
}

# ── 스토리지 & 통계 ──────────────────────────────────────────────────────────
STORAGE_DIR = Path("/app/storage")
STATS_FILE = STORAGE_DIR / "stats.json"


def _load_stats() -> dict:
    try:
        if STATS_FILE.exists():
            return json.loads(STATS_FILE.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {"by_product": {}, "by_plan": {}, "by_age": {}, "total": 0}


def _save_stats(stats: dict) -> None:
    try:
        STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        STATS_FILE.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass


def record_recommendation(rec: dict) -> None:
    stats = _load_stats()
    stats["total"] = stats.get("total", 0) + 1
    product = rec["primary"]
    plan = rec["plan"]
    age = st.session_state.get("age", "unknown")
    stats["by_product"][product] = stats["by_product"].get(product, 0) + 1
    stats["by_plan"][plan] = stats["by_plan"].get(plan, 0) + 1
    stats["by_age"][age] = stats["by_age"].get(age, 0) + 1
    _save_stats(stats)


def _is_admin() -> bool:
    roles_header = st.context.headers.get("X-User-Roles", "")
    if not roles_header:
        return True  # 로컬 개발 환경
    roles = {r.strip() for r in roles_header.split(",")}
    return bool(roles & {"staff", "admin"})

TOTAL_STEPS = 5

# ── Session state 초기화 ────────────────────────────────────────────────────
def init_state():
    defaults = {
        "step": 0,
        "age": None,
        "level": None,
        "subjects": None,
        "has_device": None,
        "duration_pref": None,
        "detail_product": None,
        "rec_recorded": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()


# ── 추천 로직 ───────────────────────────────────────────────────────────────
def get_recommendation():
    age = st.session_state.age
    level = st.session_state.level
    subjects = st.session_state.subjects
    has_device = st.session_state.has_device
    dur = st.session_state.duration_pref

    subject_count = len(subjects) if subjects else 0
    all_subjects = {"영어", "한글", "수학"}
    selected_subjects = set(subjects) if subjects else set()

    # 토도원 우선 추천 조건
    recommend_won = (
        selected_subjects == all_subjects
        or subject_count >= 2
        or not has_device
    )

    if recommend_won:
        primary = "토도원"
        # 기간 추천
        if dur == "6개월 미만":
            plan = "1년"
            plan_reason = "토도원은 최단 1년 상품부터 시작할 수 있어요."
        elif dur == "1년":
            plan = "1년"
            plan_reason = "1년 상품으로 영어·한글·수학을 모두 경험해 보세요!"
        elif dur == "1년 이상":
            plan = "18개월"
            plan_reason = "18개월로 더 깊이 있는 학습을 완성해 보세요."
        else:
            plan = "2년"
            plan_reason = "2년 코스로 완전한 학습 커리큘럼을 완성하세요!"

        # 패드 미보유 메시지
        device_msg = ""
        if not has_device:
            device_msg = "전용 학습 패드가 포함되어 있어 별도 기기 구매 없이 바로 시작할 수 있어요. 💡"

        # 대안 상품
        alt = []
        if "영어" in selected_subjects and subject_count == 1:
            alt = ["토도영어"]
        elif "한글" in selected_subjects and subject_count == 1:
            alt = ["토도한글"]
        elif "수학" in selected_subjects and subject_count == 1:
            alt = ["토도수학"]
        else:
            # 관심 과목별 단품 조합 안내
            for s in selected_subjects:
                if s == "영어":
                    alt.append("토도영어")
                elif s == "한글":
                    alt.append("토도한글")
                elif s == "수학":
                    alt.append("토도수학")

        return {
            "primary": primary,
            "plan": plan,
            "plan_reason": plan_reason,
            "device_msg": device_msg,
            "alt": alt,
        }
    else:
        # 단일 과목 추천
        subject = list(selected_subjects)[0] if selected_subjects else "영어"
        product_map = {"영어": "토도영어", "한글": "토도한글", "수학": "토도수학"}
        primary = product_map.get(subject, "토도영어")

        if dur == "6개월 미만" and primary != "토도수학":
            plan = "6개월"
            plan_reason = "부담 없이 6개월로 시작해 보세요!"
        else:
            plan = "1년"
            plan_reason = "1년 코스로 탄탄하게 실력을 쌓아 보세요."

        return {
            "primary": primary,
            "plan": plan,
            "plan_reason": plan_reason,
            "device_msg": "",
            "alt": [],
        }


# ── UI 헬퍼 ────────────────────────────────────────────────────────────────
def progress_bar(step, total):
    pct = int((step / total) * 100)
    st.markdown(f'<div class="progress-label">{step}/{total} 단계</div>', unsafe_allow_html=True)
    st.progress(pct)

def back_button():
    if st.session_state.step > 1:
        if st.button("← 이전", key="back"):
            st.session_state.step -= 1
            st.rerun()


# ── 화면 렌더링 ────────────────────────────────────────────────────────────

def render_welcome():
    st.markdown("""
    <div style="text-align:center; padding: 2.5rem 1rem 1.5rem 1rem;">
        <div style="font-size:4rem; margin-bottom:0.5rem;">🌟</div>
        <h1 style="color:#FF6B35; font-size:2rem; margin:0 0 0.5rem 0;">토도 설계사</h1>
        <p style="color:#666; font-size:1.05rem; margin:0 0 2rem 0;">
            몇 가지 질문으로<br><b>우리 아이에게 딱 맞는 토도 상품</b>을 추천해 드려요!
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀  시작하기", key="start", type="primary"):
            st.session_state.step = 1
            st.rerun()

    if _is_admin():
        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b, col_c = st.columns([2, 1, 2])
        with col_b:
            if st.button("🛠️ 관리자", key="go_admin"):
                st.session_state.step = 9
                st.rerun()


def render_step1():
    progress_bar(1, TOTAL_STEPS)
    st.markdown("""
    <div class="question-box">
        <div class="step-badge">STEP 1</div>
        <div class="question-title">아이가 몇 살인가요?</div>
        <div class="question-sub">연령대를 선택해 주세요.</div>
    </div>
    """, unsafe_allow_html=True)

    options = [
        ("👶  2 ~ 3세", "2-3세"),
        ("🧒  4 ~ 5세", "4-5세"),
        ("🧒  6 ~ 7세", "6-7세"),
        ("📚  8세 이상", "8세이상"),
    ]
    for label, val in options:
        if st.button(label, key=f"age_{val}"):
            st.session_state.age = val
            st.session_state.step = 2
            st.rerun()


def render_step2():
    progress_bar(2, TOTAL_STEPS)
    st.markdown("""
    <div class="question-box">
        <div class="step-badge">STEP 2</div>
        <div class="question-title">현재 학습 수준은 어느 정도인가요?</div>
        <div class="question-sub">현재 아이의 학습 상태를 선택해 주세요.</div>
    </div>
    """, unsafe_allow_html=True)

    options = [
        ("🌱  이제 막 시작해요", "초급"),
        ("🌿  어느 정도 알아요", "중급"),
        ("🌳  꽤 잘해요", "고급"),
    ]
    for label, val in options:
        if st.button(label, key=f"level_{val}"):
            st.session_state.level = val
            st.session_state.step = 3
            st.rerun()

    back_button()


def render_step3():
    progress_bar(3, TOTAL_STEPS)
    st.markdown("""
    <div class="question-box">
        <div class="step-badge">STEP 3</div>
        <div class="question-title">어떤 과목에 관심 있으신가요?</div>
        <div class="question-sub">해당하는 것을 모두 선택해 주세요. (복수 선택 가능)</div>
    </div>
    """, unsafe_allow_html=True)

    if "subject_selection" not in st.session_state:
        st.session_state.subject_selection = []

    cols = st.columns(3)
    subject_list = [("🇺🇸 영어", "영어"), ("🇰🇷 한글", "한글"), ("🔢 수학", "수학")]

    for i, (label, val) in enumerate(subject_list):
        with cols[i]:
            checked = val in st.session_state.subject_selection
            if st.checkbox(label, value=checked, key=f"subj_{val}"):
                if val not in st.session_state.subject_selection:
                    st.session_state.subject_selection.append(val)
            else:
                if val in st.session_state.subject_selection:
                    st.session_state.subject_selection.remove(val)

    st.markdown("<br>", unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        back_button()
    with col_b:
        if st.button("다음 →", key="step3_next", type="primary"):
            if st.session_state.subject_selection:
                st.session_state.subjects = list(st.session_state.subject_selection)
                st.session_state.step = 4
                st.rerun()
            else:
                st.warning("과목을 하나 이상 선택해 주세요.")


def render_step4():
    progress_bar(4, TOTAL_STEPS)
    st.markdown("""
    <div class="question-box">
        <div class="step-badge">STEP 4</div>
        <div class="question-title">학습용 태블릿/패드가 있나요?</div>
        <div class="question-sub">기기 보유 여부에 따라 최적 상품이 달라져요.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("📱  네, 있어요", key="device_yes"):
            st.session_state.has_device = True
            st.session_state.step = 5
            st.rerun()
    with col2:
        if st.button("❌  없어요", key="device_no"):
            st.session_state.has_device = False
            st.session_state.step = 5
            st.rerun()

    back_button()


def render_step5():
    progress_bar(5, TOTAL_STEPS)
    st.markdown("""
    <div class="question-box">
        <div class="step-badge">STEP 5</div>
        <div class="question-title">얼마나 이용할 예정인가요?</div>
        <div class="question-sub">선호하는 학습 기간을 선택해 주세요.</div>
    </div>
    """, unsafe_allow_html=True)

    options = [
        ("⏱️  6개월 미만으로 체험해보고 싶어요", "6개월 미만"),
        ("📅  1년 정도 꾸준히 하고 싶어요", "1년"),
        ("🏆  1년 이상 길게 하고 싶어요", "1년 이상"),
        ("💎  최대한 길게 (2년 이상)", "2년 이상"),
    ]
    for label, val in options:
        if st.button(label, key=f"dur_{val}"):
            st.session_state.duration_pref = val
            st.session_state.step = 6
            st.rerun()

    back_button()


def render_result():
    rec = get_recommendation()
    if not st.session_state.get("rec_recorded"):
        record_recommendation(rec)
        st.session_state.rec_recorded = True

    product = PRODUCTS[rec["primary"]]

    st.markdown(f"""
    <div class="rec-card">
        <div style="font-size:0.9rem; opacity:0.85; margin-bottom:0.3rem;">🎉 맞춤 추천 상품</div>
        <h2>{product['emoji']}  {rec['primary']}</h2>
        <p>{product['desc']}</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button(f"📖 {rec['primary']} 자세히 보기", key="detail_primary"):
        st.session_state.detail_product = rec["primary"]
        st.session_state.step = 7
        st.rerun()

    # 추천 플랜
    st.markdown(f"""
    <div class="plan-card">
        <h4>📦  추천 플랜: {rec['plan']}</h4>
        <p>{rec['plan_reason']}</p>
    </div>
    """, unsafe_allow_html=True)

    # 패드 포함 메시지
    if rec["device_msg"]:
        st.info(rec["device_msg"])

    # 선택 요약
    st.markdown("#### 📋 입력 내용 요약")
    summary_cols = st.columns(3)
    with summary_cols[0]:
        st.metric("연령", st.session_state.age or "-")
    with summary_cols[1]:
        st.metric("학습 수준", st.session_state.level or "-")
    with summary_cols[2]:
        subj_str = " · ".join(st.session_state.subjects) if st.session_state.subjects else "-"
        st.metric("관심 과목", subj_str)

    # 대안 상품
    if rec["alt"]:
        st.markdown("#### 🔄 다른 선택지")
        for alt_name in rec["alt"]:
            if alt_name != rec["primary"]:
                alt_p = PRODUCTS[alt_name]
                plans_str = " / ".join([p[0] for p in alt_p["plans"]])
                st.markdown(f"""
                <div class="alt-card">
                    <h4>{alt_p['emoji']}  {alt_name}  <span style="font-weight:400;font-size:0.85rem;color:#aaa;">({plans_str})</span></h4>
                    <p>{alt_p['desc']}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"📖 {alt_name} 자세히 보기", key=f"detail_{alt_name}"):
                    st.session_state.detail_product = alt_name
                    st.session_state.step = 7
                    st.rerun()

    # 토도원 상품 플랜 전체 보기
    if rec["primary"] == "토도원":
        with st.expander("토도원 전체 플랜 보기"):
            for plan_name, plan_desc in PRODUCTS["토도원"]["plans"]:
                st.markdown(f"- **{plan_name}**: {plan_desc}")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("⚖️  다른 상품과 비교하기", key="go_compare"):
        st.session_state.step = 8
        st.rerun()
    if st.button("🔄  처음부터 다시 하기", key="restart"):
        for key in ["step", "age", "level", "subjects", "has_device", "duration_pref", "subject_selection", "rec_recorded", "detail_product"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()


def render_detail():
    name = st.session_state.get("detail_product", "토도원")
    product = PRODUCTS.get(name, PRODUCTS["토도원"])

    st.markdown(f"""
    <div class="rec-card">
        <div style="font-size:0.9rem; opacity:0.85; margin-bottom:0.3rem;">📖 상품 상세 정보</div>
        <h2>{product['emoji']}  {name}</h2>
        <p>{product['desc']}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("권장 연령", product["age_range"])
        st.metric("포함 과목", " · ".join(product["subjects"]))
    with col2:
        st.metric("가격대 안내", product["price_hint"])
        st.metric("전용 기기 포함", "포함 ✅" if product["device_included"] else "미포함")

    st.markdown('<div class="detail-section">', unsafe_allow_html=True)
    st.markdown("#### 📚 커리큘럼")
    for item in product["curriculum"]:
        st.markdown(f'<div class="curriculum-item">• {item}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="detail-section">', unsafe_allow_html=True)
    st.markdown("#### 📦 이용권 옵션")
    for plan_name, plan_desc in product["plans"]:
        st.markdown(f"- **{plan_name}**: {plan_desc}")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("← 결과로 돌아가기", key="back_from_detail"):
            st.session_state.step = 6
            st.rerun()
    with col_b:
        if st.button("⚖️ 다른 상품과 비교", key="compare_from_detail"):
            st.session_state.step = 8
            st.rerun()


def render_comparison():
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 0.5rem 0;">
        <h2 style="color:#FF6B35; margin:0;">⚖️ 상품 비교</h2>
        <p style="color:#888; font-size:0.95rem;">모든 토도 상품을 한눈에 비교해 보세요.</p>
    </div>
    """, unsafe_allow_html=True)

    names = list(PRODUCTS.keys())

    rows = [
        ("과목", lambda p: " / ".join(p["subjects"])),
        ("전용 기기", lambda p: "포함 ✅" if p["device_included"] else "미포함"),
        ("이용권", lambda p: " / ".join([pl[0] for pl in p["plans"]])),
        ("권장 연령", lambda p: p.get("age_range", "-")),
        ("가격대", lambda p: p.get("price_hint", "-")),
    ]

    header = "<tr><th>항목</th>" + "".join(
        f"<th>{PRODUCTS[n]['emoji']}<br>{n}</th>" for n in names
    ) + "</tr>"

    data_rows = ""
    for label, fn in rows:
        data_rows += f'<tr><td class="compare-row-label">{label}</td>'
        for n in names:
            data_rows += f"<td>{fn(PRODUCTS[n])}</td>"
        data_rows += "</tr>"

    st.markdown(f"""
    <table class="compare-table">
        <thead>{header}</thead>
        <tbody>{data_rows}</tbody>
    </table>
    """, unsafe_allow_html=True)

    st.markdown("#### 각 상품 자세히 보기")
    cols = st.columns(len(names))
    for i, name in enumerate(names):
        with cols[i]:
            if st.button(f"{PRODUCTS[name]['emoji']} {name}", key=f"compare_detail_{name}"):
                st.session_state.detail_product = name
                st.session_state.step = 7
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("← 결과로 돌아가기", key="back_from_compare"):
        st.session_state.step = 6
        st.rerun()


def render_admin():
    if not _is_admin():
        st.error("접근 권한이 없습니다. (staff 또는 admin 역할 필요)")
        if st.button("← 홈으로", key="admin_denied_back"):
            st.session_state.step = 0
            st.rerun()
        return

    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 0.5rem 0;">
        <h2 style="color:#FF6B35; margin:0;">🛠️ 관리자 대시보드</h2>
        <p style="color:#888; font-size:0.9rem;">추천 통계를 확인하세요.</p>
    </div>
    """, unsafe_allow_html=True)

    stats = _load_stats()
    st.metric("총 추천 횟수", stats.get("total", 0))

    st.markdown("#### 상품별 추천 수")
    by_product = stats.get("by_product", {})
    if by_product:
        cols = st.columns(len(PRODUCTS))
        for i, name in enumerate(PRODUCTS):
            with cols[i]:
                st.metric(f"{PRODUCTS[name]['emoji']} {name}", by_product.get(name, 0))
    else:
        st.info("아직 데이터가 없습니다.")

    st.markdown("#### 플랜별 추천 수")
    by_plan = stats.get("by_plan", {})
    if by_plan:
        plan_cols = st.columns(len(by_plan))
        for i, (plan, count) in enumerate(sorted(by_plan.items())):
            with plan_cols[i]:
                st.metric(plan, count)
    else:
        st.info("아직 데이터가 없습니다.")

    st.markdown("#### 연령대별 추천 수")
    by_age = stats.get("by_age", {})
    if by_age:
        age_order = ["2-3세", "4-5세", "6-7세", "8세이상", "unknown"]
        ordered_ages = [a for a in age_order if a in by_age]
        age_cols = st.columns(max(len(ordered_ages), 1))
        for i, age in enumerate(ordered_ages):
            with age_cols[i]:
                st.metric(age, by_age[age])
    else:
        st.info("아직 데이터가 없습니다.")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("← 홈으로 돌아가기", key="back_from_admin"):
        st.session_state.step = 0
        st.rerun()


# ── 라우팅 ──────────────────────────────────────────────────────────────────
step = st.session_state.step

if step == 0:
    render_welcome()
elif step == 1:
    render_step1()
elif step == 2:
    render_step2()
elif step == 3:
    render_step3()
elif step == 4:
    render_step4()
elif step == 5:
    render_step5()
elif step == 6:
    render_result()
elif step == 7:
    render_detail()
elif step == 8:
    render_comparison()
elif step >= 9:
    render_admin()
