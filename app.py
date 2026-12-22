
import streamlit as st
import random
import pandas as pd

st.set_page_config(
    page_title="나의 공부 유형 찾기",
    page_icon="📚",
    layout="centered"
)

# 유형 이름
TYPE_NAMES = {
    "A": "자율 설계형",
    "B": "가이드 추구형",
    "C": "소통 협력형",
    "D": "목표 집중형",
    "E": "동기 탐색형"
}

# 유형별 학습 방법과 오늘의 미션
ADVICE = {
    "A": {
        "method": "이번 주 학습 목표를 직접 정하고, 하루 단위의 작은 계획으로 나누어 실천해 보세요.",
        "mission": "오늘 공부할 과목 하나를 정하고, 시작 전에 3단계 학습 계획을 작성한 뒤 완료 여부를 체크하세요."
    },
    "B": {
        "method": "강의나 교과서의 설명을 들은 뒤 핵심 내용을 자신의 말로 다시 설명하고, 예제에 적용해 보세요.",
        "mission": "오늘 배운 개념 하나를 선택해 복습한 뒤, 핵심 내용을 세 문장으로 정리하세요."
    },
    "C": {
        "method": "친구와 서로 한 개념씩 설명하고 질문을 주고받은 뒤, 혼자서 핵심 내용을 다시 정리해 보세요.",
        "mission": "오늘 공부한 내용 중 하나를 친구에게 설명하거나 질문 2개를 만들어 서로 답해 보세요."
    },
    "D": {
        "method": "구체적인 학습 목표와 완료 기준을 정하고, 짧은 집중 시간 단위로 진행 상황을 확인해 보세요.",
        "mission": "오늘 달성할 수 있는 구체적인 목표 하나를 정하고, 정해진 시간 안에 완료한 뒤 결과를 기록하세요."
    },
    "E": {
        "method": "관심 있는 주제나 실제 생활과 공부 내용을 연결해 작은 과제부터 시작하고, 실천 후 성취를 기록해 보세요.",
        "mission": "오늘 공부할 내용 중 흥미가 생기는 부분 하나를 찾아 15분 동안 탐색하고 새롭게 알게 된 점을 기록하세요."
    }
}

# 질문 데이터
QUESTIONS = [
    ("새로운 단원을 공부하기 시작할 때 나는?", {
        "A": "학습 목표와 순서를 직접 정하고 시작한다.",
        "B": "선생님이나 인터넷 강의의 설명을 먼저 듣는다.",
        "C": "친구와 함께 공부하거나 서로 내용을 이야기한다.",
        "D": "이번 단원에서 달성할 구체적인 목표를 먼저 정한다.",
        "E": "부모님이나 선생님이 공부하라고 해야 시작하는 편이다."
    }),
    ("공부하다가 모르는 문제가 나왔을 때 나는?", {
        "A": "교과서나 다른 자료를 찾아 스스로 해결하려 한다.",
        "B": "선생님이나 강의의 해설을 참고한다.",
        "C": "친구에게 물어보거나 함께 해결한다.",
        "D": "정해둔 목표를 달성하기 위해 여러 방법으로 끝까지 도전한다.",
        "E": "일단 답이나 풀이를 외우고 넘어가는 경우가 많다."
    }),
    ("나에게 가장 큰 공부 동기는 무엇인가?", {
        "A": "스스로 계획한 일을 완수했을 때의 만족감",
        "B": "선생님이나 강의의 도움을 통해 이해가 깊어지는 것",
        "C": "친구와 함께 배우고 서로 성장하는 것",
        "D": "원하는 성적이나 목표를 달성하는 것",
        "E": "부모님의 기대나 주변의 요구에 부응하는 것"
    }),
    ("시험이 다가왔을 때 나의 공부 방식은?", {
        "A": "과목별 우선순위와 학습량을 직접 정한다.",
        "B": "학원이나 선생님이 제시한 계획에 따라 공부한다.",
        "C": "친구와 함께 문제를 풀고 서로 질문한다.",
        "D": "목표 점수를 정하고 그에 맞춰 학습량을 조절한다.",
        "E": "시험 범위의 내용을 반복해서 암기하는 데 집중한다."
    }),
    ("계획했던 공부를 제대로 하지 못했을 때 나는?", {
        "A": "원인을 분석하고 다음 계획을 스스로 수정한다.",
        "B": "선생님이나 주변 사람에게 조언을 구한다.",
        "C": "친구와 공부 상황을 공유하고 다시 시작한다.",
        "D": "목표 달성을 위해 남은 시간을 계산해 계획을 재조정한다.",
        "E": "누군가 다시 공부하라고 이야기해 줄 때까지 미루는 편이다."
    }),
    ("수업에서 배운 내용이 잘 이해되지 않을 때 나는?", {
        "A": "다른 자료를 찾아보며 혼자 이해하려고 노력한다.",
        "B": "선생님이나 인터넷 강의를 통해 다시 설명을 듣는다.",
        "C": "친구와 서로 설명하면서 이해하려고 한다.",
        "D": "이해할 때까지 관련 문제를 풀며 목표를 달성하려 한다.",
        "E": "일단 외우고 넘어가거나 별다른 추가 학습을 하지 않는다."
    }),
    ("수행평가나 과제가 주어졌을 때 나는?", {
        "A": "마감일까지의 계획을 직접 세워 진행한다.",
        "B": "선생님이 안내한 방법이나 예시를 참고해 진행한다.",
        "C": "친구들과 의견을 나누며 아이디어를 발전시킨다.",
        "D": "좋은 결과물을 만들기 위한 구체적인 목표를 설정한다.",
        "E": "부모님이나 주변에서 챙겨줘야 본격적으로 시작한다."
    }),
    ("공부하면서 가장 어렵게 느끼는 상황은?", {
        "A": "스스로 계획을 세웠지만 실천하지 못하는 상황",
        "B": "참고할 설명이나 학습 지침이 부족한 상황",
        "C": "함께 공부하거나 질문할 사람이 없는 상황",
        "D": "노력해도 목표한 성과가 나오지 않는 상황",
        "E": "공부해야 할 이유나 흥미를 찾기 어려운 상황"
    }),
    ("새로운 공부 방법을 시도해야 한다면 나는?", {
        "A": "나에게 맞는 방법인지 직접 실험해 보고 결정한다.",
        "B": "선생님이나 전문가가 추천한 방법을 먼저 시도한다.",
        "C": "친구들과 함께 새로운 방법을 적용해 본다.",
        "D": "학습 효과가 목표 달성에 도움이 되는지 확인한다.",
        "E": "특별히 새로운 방법을 시도하기보다는 기존의 암기 방식을 유지한다."
    }),
    ("나의 평소 학습 태도와 가장 가까운 것은?", {
        "A": "누가 시키지 않아도 스스로 공부할 내용을 찾아 실천한다.",
        "B": "체계적인 설명과 학습 지침이 있을 때 공부가 잘된다.",
        "C": "다른 사람과 함께 공부할 때 더 적극적으로 참여한다.",
        "D": "달성하고 싶은 목표가 뚜렷할수록 집중력이 높아진다.",
        "E": "공부의 필요성을 크게 느끼지 못하지만 주변의 권유로 공부하는 경우가 많다."
    })
]

# 검사 초기화
def reset_test():
    st.session_state.started = True
    st.session_state.finished = False
    st.session_state.answer_orders = [
        random.sample(list("ABCDE"), 5)
        for _ in QUESTIONS
    ]

if "started" not in st.session_state:
    st.session_state.started = False

if "finished" not in st.session_state:
    st.session_state.finished = False


# 첫 화면
if not st.session_state.started:
    st.title("나의 공부 유형에 맞는 공부방법 찾기")
    st.caption("정연수, 전지민, 김주하")

    st.write("총 10문항 · 약 3분 · 정답은 없습니다.")
    st.info(
        "응답 결과는 후속 탐구 활동을 위해 기록·분석될 수 있습니다. "
        "이 페이지는 응답을 서버에 자동 저장하지 않습니다."
    )

    if st.button("검사 시작하기", type="primary"):
        reset_test()
        st.rerun()


# 질문 화면
elif not st.session_state.finished:

    st.title("나의 학습 습관 알아보기")

    with st.form("survey_form"):

        answers = []

        for i, (question, options) in enumerate(QUESTIONS):

            st.subheader(f"Q{i+1}. {question}")

            order = st.session_state.answer_orders[i]

            display_options = [
                f"{chr(65+j)}. {options[t]}"
                for j, t in enumerate(order)
            ]

            selected = st.radio(
                "가장 가까운 답변을 선택하세요.",
                display_options,
                key=f"question_{i}",
                index=None
            )

            answers.append((selected, order))

            st.divider()

        submitted = st.form_submit_button(
            "결과 확인하기",
            type="primary"
        )

    if submitted:

        if any(answer[0] is None for answer in answers):
            st.warning("모든 문항에 답변해 주세요.")

        else:
            scores = {t: 0 for t in "ABCDE"}

            for selected, order in answers:
                displayed_letter = selected[0]
                position = ord(displayed_letter) - 65
                actual_type = order[position]
                scores[actual_type] += 1

            st.session_state.scores = scores
            st.session_state.finished = True
            st.rerun()


# 결과 화면
else:

    st.title("나의 학습유형 분석 결과")

    scores = st.session_state.scores
    max_score = max(scores.values())

    top_types = [
        t for t in "ABCDE"
        if scores[t] == max_score
    ]

    if len(top_types) == 1:
        main_type = top_types[0]
        st.success(f"당신의 학습 유형은 '{TYPE_NAMES[main_type]}'입니다!")

    else:
        names = " + ".join(TYPE_NAMES[t] for t in top_types)
        st.success(f"당신의 학습 유형은 '{names}' 복합유형입니다!")

    st.subheader("유형별 점수")

    chart_data = pd.DataFrame({
        "유형": [TYPE_NAMES[t] for t in "ABCDE"],
        "응답 횟수": [scores[t] for t in "ABCDE"]
    }).set_index("유형")

    st.bar_chart(chart_data)

    st.caption("각 유형의 응답 횟수이며, 총점은 10점입니다.")

    st.subheader("나에게 맞는 학습 방법")

    for t in top_types:
        st.markdown(f"**{TYPE_NAMES[t]}**")
        st.write(ADVICE[t]["method"])

    st.subheader("오늘의 학습 미션")

    for t in top_types:
        st.markdown(f"**{TYPE_NAMES[t]} 미션**")
        st.info(ADVICE[t]["mission"])

    st.divider()

    if st.button("다시 검사하기"):
        st.session_state.started = False
        st.session_state.finished = False
        st.rerun()
