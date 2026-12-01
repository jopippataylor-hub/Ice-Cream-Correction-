import random

import streamlit as st

from main import QUESTIONS, normalize_answer


def reset_game() -> None:
    for key in ("question_order", "question_index", "score", "answered", "correct"):
        st.session_state.pop(key, None)


st.set_page_config(page_title="Ice Cream Correction", page_icon="🍦")

if "question_order" not in st.session_state:
    question_order = list(range(len(QUESTIONS)))
    random.shuffle(question_order)
    st.session_state.game_id = st.session_state.get("game_id", 0) + 1
    st.session_state.question_order = question_order
    st.session_state.question_index = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.correct = False

st.title("🍦 Ice Cream Correction 🍦")
st.write("Fix each sentence from the speaking test. Earn one ice cream for every correct correction!")

total_questions = len(st.session_state.question_order)
question_index = st.session_state.question_index

if question_index == total_questions:
    st.progress(1.0)
    st.header("Round complete!")
    st.metric("Ice creams earned", f"{st.session_state.score} / {total_questions}")
    if st.session_state.score:
        st.write("Your ice creams: " + "🍦 " * st.session_state.score)
    else:
        st.write("No ice creams this round — have another go!")
    st.button("Play again", type="primary", on_click=reset_game)
else:
    st.progress(question_index / total_questions)
    st.subheader(f"Question {question_index + 1} of {total_questions}")

    question = QUESTIONS[st.session_state.question_order[question_index]]
    st.markdown("**Correct this sentence:**")
    st.info(question.sentence)

    with st.expander("Need a hint?"):
        st.write(question.hint)

    with st.form(key=f"answer_form_{st.session_state.game_id}_{question_index}"):
        answer = st.text_input("Your correction", disabled=st.session_state.answered)
        submitted = st.form_submit_button("Check my correction", type="primary", disabled=st.session_state.answered)

    if submitted and not st.session_state.answered:
        st.session_state.correct = normalize_answer(answer) == normalize_answer(question.answer)
        st.session_state.answered = True
        if st.session_state.correct:
            st.session_state.score += 1

    if st.session_state.answered:
        if st.session_state.correct:
            st.success("Correct! You earned an ice cream. 🍦")
        else:
            st.error("Not quite! The correction is:")
            st.info(question.answer)

        next_label = "See my score" if question_index + 1 == total_questions else "Next question"
        if st.button(next_label, type="primary", key=f"next_{question_index}"):
            st.session_state.question_index += 1
            st.session_state.answered = False
            st.session_state.correct = False
            st.rerun()