"""
quiz_generator.py — Quiz Generator page.

Students enter a topic and receive an auto-generated MCQ quiz
with correct answers and explanations.
"""

import streamlit as st
from utils.gemini_helper import generate_quiz
from utils.db_helper import save_query, get_history


def render():
    """Render the Quiz Generator page."""

    # ── Header ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="page-header">
            <h1>🧠 Quiz Generator</h1>
            <p>Generate custom quizzes on any topic to test your knowledge.
            Choose the number of questions and difficulty level.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Input Area ───────────────────────────────────────────
    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        topic = st.text_input(
            "📚 Enter a topic",
            placeholder="e.g., Computer Networks, Organic Chemistry...",
            key="quiz_topic",
        )

    with col2:
        num_questions = st.selectbox(
            "📊 Number of Questions",
            options=[3, 5, 7, 10],
            index=1,
            key="quiz_count",
        )

    with col3:
        difficulty = st.selectbox(
            "⚡ Difficulty Level",
            options=["Easy", "Medium", "Hard"],
            index=1,
            key="quiz_difficulty",
        )

    # ── Quick Topics ─────────────────────────────────────────
    st.markdown("**💡 Popular quiz topics:**")
    topic_cols = st.columns(5)
    quick_topics = [
        "Computer Networks",
        "DBMS",
        "Cell Biology",
        "Calculus",
        "World War II",
    ]

    selected_topic = None
    for i, qt in enumerate(quick_topics):
        with topic_cols[i]:
            if st.button(qt, key=f"qt_{i}", use_container_width=True):
                selected_topic = qt

    active_topic = selected_topic if selected_topic else topic

    # ── Generate Quiz ────────────────────────────────────────
    generate_btn = st.button(
        "🎯 Generate Quiz", use_container_width=True, type="primary"
    )

    if generate_btn or selected_topic:
        if not active_topic:
            st.warning("⚠️ Please enter a topic first.")
            return

        with st.spinner(
            f"🧠 Generating {num_questions} {difficulty} questions on "
            f"**{active_topic}**..."
        ):
            try:
                response = generate_quiz(active_topic, num_questions, difficulty)

                # Save to database
                query_label = (
                    f"{active_topic} ({num_questions} Qs, {difficulty})"
                )
                save_query("Quiz Generator", query_label, response)

                # Display quiz
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="result-header">
                        <h2>📝 Quiz: {active_topic}</h2>
                        <p>{num_questions} questions · {difficulty} difficulty</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.markdown(response)

                # Download buttons
                col_a, col_b = st.columns(2)
                with col_a:
                    st.download_button(
                        label="📥 Download Quiz (TXT)",
                        data=response,
                        file_name=f"{active_topic.replace(' ', '_')}_quiz.txt",
                        mime="text/plain",
                    )
                with col_b:
                    st.download_button(
                        label="📥 Download Quiz (MD)",
                        data=response,
                        file_name=f"{active_topic.replace(' ', '_')}_quiz.md",
                        mime="text/markdown",
                    )

            except Exception as e:
                st.error(f"❌ Error generating quiz: {e}")

    # ── History Section ──────────────────────────────────────
    st.markdown("---")
    with st.expander("📜 Previous Quizzes", expanded=False):
        history = get_history(feature="Quiz Generator", limit=5)
        if history:
            for record in history:
                st.markdown(
                    f"**{record['query_text']}** — "
                    f"*{record['created_at'][:16].replace('T', ' ')}*"
                )
                with st.expander(f"View: {record['query_text']}", expanded=False):
                    st.markdown(record["response"])
        else:
            st.info("No previous quizzes yet. Generate your first quiz!")
