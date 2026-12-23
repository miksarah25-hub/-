
import streamlit as st
import random
import pandas as pd
import requests
import uuid

def save_response(answers, main_type):

    url = st.secrets["google_sheet"]["apps_script_url"]

    data = {
        "id": str(uuid.uuid4()),
        "answers": answers,
        "main_type": main_type
    }

    response = requests.post(
        url,
        json=data,
        timeout=20
    )

    response.raise_for_status()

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
TYPE_DESCRIPTIONS = {
    "A": "스스로 학습 목표와 계획을 세우고 주도적으로 공부하는 유형입니다.",
    "B": "교사나 강의 등 체계적인 설명과 안내를 통해 학습 효과를 높이는 유형입니다.",
    "C": "친구와 의견을 나누고 서로 설명하는 과정에서 학습 효과를 높이는 유형입니다.",
    "D": "명확한 목표와 성취 기준이 있을 때 집중력과 학습 의욕이 높아지는 유형입니다.",
    "E": "공부의 필요성과 흥미를 발견하는 과정이 학습 참여에 중요한 유형입니다."
}

# 유형별 학습 방법과 오늘의 미션
ADVICE = {
    "A": {
        "method": "먼저 스스로 학습 목표를 설정하고, 이를 하루 단위의 구체적인 계획으로 나누어 실천해 보세요.\n공부를 마친 후에는 계획한 내용과 실제로 수행한 내용을 비교하며 부족했던 부분을 점검하는 것이 좋습니다.\n자신에게 맞는 학습 순서를 직접 찾아가면서 계획을 지속적으로 수정하면 더욱 효과적인 자기주도학습이 가능합니다.",
        "mission": "오늘 공부할 과목 하나를 정하고, 시작 전에 3단계 학습 계획을 작성한 뒤 완료 여부를 체크하세요."
    },
    "B": {
        "method": "새로운 개념을 공부할 때는 교과서나 인터넷 강의 등 체계적인 설명을 먼저 활용해 보세요.\n설명을 들은 뒤에는 핵심 내용을 자신의 말로 다시 정리하고, 관련 예제나 문제에 적용하는 과정이 중요합니다.\n단순히 설명을 반복해서 듣는 데 그치지 않고 스스로 이해한 내용을 설명할 수 있는지 확인하면 학습 효과를 높일 수 있습니다.",
        "mission": "오늘 배운 개념 하나를 선택해 복습한 뒤, 핵심 내용을 세 문장으로 정리하세요."
    },
    "C": {
        "method": "친구와 함께 공부하면서 서로 모르는 내용을 질문하고 설명하는 방식으로 학습해 보세요.\n자신이 알고 있는 내용을 다른 사람에게 설명하면 개념을 정확히 이해했는지 확인할 수 있습니다.\n함께 공부한 이후에는 혼자서 핵심 내용을 다시 정리하고 문제를 풀어 보며 실제 이해도를 점검하는 것이 좋습니다.",
        "mission": "오늘 공부한 내용 중 하나를 친구에게 설명하거나 질문 2개를 만들어 서로 답해 보세요."
    },
    "D": {
        "method": "공부를 시작하기 전에 달성하고 싶은 목표와 구체적인 완료 기준을 설정해 보세요.\n목표를 너무 막연하게 정하기보다는 문제 풀이 개수나 학습할 개념의 범위처럼 확인할 수 있는 기준을 활용하는 것이 좋습니다.\n학습이 끝난 후에는 목표 달성 여부와 결과를 기록하여 다음 학습 계획에 반영해 보세요.",
        "mission": "오늘 달성할 수 있는 구체적인 목표 하나를 정하고, 정해진 시간 안에 완료한 뒤 결과를 기록하세요."
    },
    "E": {
        "method": "공부를 시작하기 어려울 때는 학습 내용 중 자신이 흥미를 느끼는 부분부터 찾아보세요.\n교과서의 개념을 실제 생활이나 관심 있는 분야와 연결하면 공부해야 하는 이유를 발견하는 데 도움이 됩니다.\n처음부터 많은 양을 공부하기보다는 작은 과제를 실천하고, 새롭게 알게 된 점을 기록하면서 학습 동기를 형성해 보세요.",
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
    for i in range(10):
        st.session_state.pop(f"question_{i}", None)

    st.session_state.started = True
    st.session_state.finished = False
    st.session_state.current_question = 0
    st.session_state.responses = {}

    st.session_state.answer_orders = [
        random.sample(list("ABCDE"), 5)
        for _ in QUESTIONS
    ]

if "started" not in st.session_state:
    st.session_state.started = False

if "finished" not in st.session_state:
    st.session_state.finished = False

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

# 첫 화면
if not st.session_state.started:
    st.title("나의 공부 유형에 맞는 공부방법 찾기")
    st.caption("정연수, 전지민, 김주하")

    st.write("총 10문항 · 약 3분 · 정답은 없습니다.")
    st.info(
    "응답 결과는 학습 유형 분석을 위한 후속 탐구 활동에 활용됩니다. "
    "이름과 학번은 입력받지 않으며, 응답은 분석 목적으로 저장됩니다."
)

    if st.button("검사 시작하기", type="primary"):
        reset_test()
        st.rerun()

# 질문 화면
elif not st.session_state.finished:

    i = st.session_state.current_question

    question, options = QUESTIONS[i]
    order = st.session_state.answer_orders[i]

    st.title("나의 학습 습관 알아보기")

    st.progress((i + 1) / len(QUESTIONS))
    st.caption(f"QUESTION {i+1} / {len(QUESTIONS)}")

    st.divider()

    st.subheader(f"Q{i+1}. {question}")

    display_options = [
        f"{chr(65+j)}. {options[t]}"
        for j, t in enumerate(order)
    ]

    # 이전에 선택한 답변 불러오기
    saved_answer = st.session_state.responses.get(i)

    selected_index = (
        display_options.index(saved_answer)
        if saved_answer in display_options
        else None
    )

    selected = st.radio(
        "가장 가까운 답변을 선택하세요.",
        display_options,
        key=f"question_{i}",
        index=selected_index
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "← 이전",
            disabled=(i == 0),
            use_container_width=True
        ):

            if selected is not None:
                st.session_state.responses[i] = selected

            st.session_state.current_question -= 1
            st.rerun()

    with col2:

        if i < len(QUESTIONS) - 1:

            if st.button(
                "다음 →",
                type="primary",
                use_container_width=True
            ):

                if selected is None:
                    st.warning("답변을 선택해 주세요.")

                else:
                    st.session_state.responses[i] = selected
                    st.session_state.current_question += 1
                    st.rerun()

       
        else:

            if st.button(
                "결과 확인하기",
                type="primary",
                use_container_width=True
            ):

                if selected is None:
                    st.warning("답변을 선택해 주세요.")

                else:
                    st.session_state.responses[i] = selected

                    if len(st.session_state.responses) != len(QUESTIONS):
                        st.warning("모든 문항에 답변해 주세요.")

                    else:

                        scores = {t: 0 for t in "ABCDE"}
                        answers_for_sheet = []

                        for j in range(len(QUESTIONS)):

                            answer = st.session_state.responses[j]

                            displayed_letter = answer[0]
                            position = ord(displayed_letter) - 65

                            actual_type = st.session_state.answer_orders[j][position]

                            scores[actual_type] += 1
                            answers_for_sheet.append(actual_type)

                        # 가장 높은 점수를 받은 유형 계산
                        max_score = max(scores.values())

                        top_types = [
                            t for t in "ABCDE"
                            if scores[t] == max_score
                        ]

                        # 주요 학습 유형 이름 생성
                        main_type = " + ".join(
                            TYPE_NAMES[t] for t in top_types
                        )

                        # Google Sheets에 응답 저장
                        try:
                            save_response(answers_for_sheet, main_type)

                        except Exception as e:
                            st.error(f"응답 저장에 실패했습니다: {e}")
                            st.stop()

                        # 검사 결과 저장
                        st.session_state.scores = scores
                        st.session_state.finished = True

                        st.rerun()


# 결과 화면
else:

    scores = st.session_state.scores
    max_score = max(scores.values())

    top_types = [
        t for t in "ABCDE"
        if scores[t] == max_score
    ]

    # 가장 높은 유형을 크게 표시
    st.markdown(
        "<h1 style='text-align:center; font-size:38px;'>"
        "나의 학습유형 분석 결과"
        "</h1>",
        unsafe_allow_html=True
    )

    st.divider()

    names = " + ".join(TYPE_NAMES[t] for t in top_types)

    st.markdown(
        f"""
        <div style="
            text-align:center;
            padding:25px 10px;
            border-radius:15px;
            background-color:rgba(130,100,200,0.12);
            margin-bottom:20px;
        ">
            <div style="font-size:17px; margin-bottom:12px;">
                당신의 학습 유형은
            </div>
            <div style="
                font-size:32px;
                font-weight:800;
                line-height:1.5;
            ">
                {names}
            </div>
            <div style="font-size:17px; margin-top:8px;">
                {"복합유형" if len(top_types) > 1 else "유형"}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 유형별 점수
    st.subheader("유형별 점수")

    chart_data = pd.DataFrame({
        "유형": [TYPE_NAMES[t] for t in "ABCDE"],
        "응답 횟수": [scores[t] for t in "ABCDE"]
    }).set_index("유형")

    st.bar_chart(chart_data)

    st.caption("각 유형의 응답 횟수이며, 총점은 10점입니다.")

    st.divider()

    # 유형의 의미
    st.subheader("나의 학습 유형 이해하기")

    for t in top_types:

        st.markdown(f"### {TYPE_NAMES[t]}")

        st.write(TYPE_DESCRIPTIONS[t])

    st.divider()

    # 맞춤 학습 방법
    st.subheader("나에게 맞는 학습 방법")

    for t in top_types:

        st.markdown(f"### {TYPE_NAMES[t]}")

        st.write(ADVICE[t]["method"])

    st.divider()

    # 오늘의 학습 미션
    st.subheader("오늘의 학습 미션")

    for t in top_types:

        st.markdown(f"**{TYPE_NAMES[t]} 미션**")

        st.info(ADVICE[t]["mission"])

    st.divider()

    if st.button("다시 검사하기", type="primary"):

        st.session_state.started = False
        st.session_state.finished = False

        st.rerun()
