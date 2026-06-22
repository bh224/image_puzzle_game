import streamlit as st
import random
import time

# 이미지 개수
PAIR_COUNT = 6
CARD_COUNT = PAIR_COUNT * 2
# 타이초(초)
TIME_LIMIT = 30
CARD_SIZE = 180

if "game_started" not in st.session_state:
    st.session_state.game_started = False

if "cards" not in st.session_state:
    st.session_state.cards = []

if "opened" not in st.session_state:
    st.session_state.opened = []

if "matched" not in st.session_state:
    st.session_state.matched = []

if "selected" not in st.session_state:
    st.session_state.selected = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = None

if "show_wrong_toast" not in st.session_state:
    st.session_state.show_wrong_toast = False


def add_card_button_style():
    st.markdown(
        f"""
        <style>
        div[data-testid="column"] div[data-testid="stButton"] button,
        div[data-testid="column"] .stButton button {{
            width: {CARD_SIZE}px !important;
            height: {CARD_SIZE}px !important;
            min-height: {CARD_SIZE}px !important;
            padding: 0 !important;
            font-size: 24px !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def start_game():

    cards = [
        {"name": "학생1", "image": "images/lion.png"},
        {"name": "학생1", "image": "images/lion.png"},
        {"name": "허수아비", "image": "images/scarecrow.png"},
        {"name": "허수아비", "image": "images/scarecrow.png"},
        {"name": "양철나무꾼", "image": "images/tinman.png"},
        {"name": "양철나무꾼", "image": "images/tinman.png"},
        {"name": "마녀", "image": "images/card_back.png"},
        {"name": "마녀", "image": "images/card_back.png"},
        {"name": "실패", "image": "images/fail_screen.png"},
        {"name": "실패", "image": "images/fail_screen.png"},
        {"name": "성공", "image": "images/success_screen.png"},
        {"name": "성공", "image": "images/success_screen.png"},
    ]
    random.shuffle(cards)

    st.session_state.cards = cards
    st.session_state.opened = [False] * CARD_COUNT
    st.session_state.matched = [False] * CARD_COUNT
    st.session_state.selected = []
    st.session_state.score = 0
    st.session_state.start_time = time.time()
    st.session_state.game_started = True


def reset_game():
    st.session_state.game_started = False


if not st.session_state.game_started:

    st.title("🧙 오즈의 마법사 같은 그림 찾기", text_alignment="center")

    # st.write("같은 그림을 찾아보세요!")

    if st.button("게임 시작", icon="🏃🏻‍♂️‍➡️"):
        start_game()
        st.rerun()

    st.image("screenshots/start_screen.png", width=800)

else:
    add_card_button_style()

    if st.session_state.show_wrong_toast:
        st.toast("땡~! 같은 그림이 아니에요.", icon="❌", duration=1)
        st.session_state.show_wrong_toast = False

    remain = TIME_LIMIT - int(time.time() - st.session_state.start_time)

    if remain <= 0:

        st.error("😢 게임 오버!")

        if st.button("다시하기"):
            reset_game()
            st.rerun()

        st.stop()

    st.subheader(f"점수 : {st.session_state.score}/{PAIR_COUNT}")

    st.subheader(f"남은 시간 : {remain}초")

    cols = st.columns(3)

    for i in range(CARD_COUNT):

        with cols[i % 3]:

            show_front = st.session_state.opened[i] or st.session_state.matched[i]

            if show_front:

                st.image(
                    st.session_state.cards[i]["image"],
                    width=CARD_SIZE,
                )

                # st.caption(
                #     st.session_state.cards[i]["name"]
                # )

            else:

                if st.button("카드뒷면", key=f"card_{i}", width=CARD_SIZE):

                    st.session_state.opened[i] = True
                    st.session_state.selected.append(i)

                    if len(st.session_state.selected) == 2:

                        first = st.session_state.selected[0]
                        second = st.session_state.selected[1]

                        if (
                            st.session_state.cards[first]["name"]
                            ==
                            st.session_state.cards[second]["name"]
                        ):
                            st.session_state.matched[first] = True
                            st.session_state.matched[second] = True

                            st.session_state.score += 1

                        else:
                            st.session_state.show_wrong_toast = True
                            st.session_state.opened[first] = False
                            st.session_state.opened[second] = False

                        st.session_state.selected = []

                    st.rerun()

    if st.session_state.score == PAIR_COUNT:

        st.success(f"🎉 게임 성공! 남은 시간 : {remain}초")

        if st.button("다시하기"):
            reset_game()
            st.rerun()
