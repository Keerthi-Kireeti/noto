"""
doubt_solver.py — Doubt Solver page.

Students can ask any academic question and receive a clear,
structured explanation with examples.
"""

import streamlit as st
from utils.gemini_helper import solve_doubt
from utils.db_helper import save_query, get_history


def render():
    """Render the Doubt Solver page."""

    # ── Header ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="page-header">
            <h1>❓ Doubt Solver</h1>
            <p>Ask any academic question and get a clear explanation
            with examples in simple language.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Input Area ───────────────────────────────────────────
    question = st.text_area(
        "🤔 Ask your question",
        placeholder="e.g., What is Deadlock in OS? How does TCP handshake work? What is mitosis?",
        height=120,
        key="doubt_input",
    )

    # ── Quick Questions ──────────────────────────────────────
    st.markdown("**💡 Example questions:**")
    example_cols = st.columns(3)
    examples = [
        "What is Deadlock in OS?",
        "Explain DNS in simple terms",
        "What is the difference between stack and queue?",
    ]

    selected_example = None
    for i, ex in enumerate(examples):
        with example_cols[i]:
            if st.button(ex, key=f"doubt_ex_{i}", use_container_width=True):
                selected_example = ex

    active_question = selected_example if selected_example else question

    # ── Solve Doubt ──────────────────────────────────────────
    solve_btn = st.button(
        "💡 Solve My Doubt", use_container_width=True, type="primary"
    )

    if solve_btn or selected_example:
        if not active_question:
            st.warning("⚠️ Please ask a question first.")
            return

        with st.spinner("🧠 Finding the best answer..."):
            try:
                response = solve_doubt(active_question)

                # Save to database
                save_query("Doubt Solver", active_question, response)

                # Display result
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="result-header">
                        <h2>💡 Answer</h2>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(response)

                # Download
                st.download_button(
                    label="📥 Download Answer",
                    data=f"Question: {active_question}\n\n{response}",
                    file_name="doubt_answer.txt",
                    mime="text/plain",
                )

            except Exception as e:
                st.error(f"❌ Error solving doubt: {e}")

    # ── History Section ──────────────────────────────────────
    st.markdown("---")
    with st.expander("📜 Previous Questions", expanded=False):
        history = get_history(feature="Doubt Solver", limit=10)
        if history:
            for record in history:
                st.markdown(
                    f"**Q:** {record['query_text'][:80]}... — "
                    f"*{record['created_at'][:16].replace('T', ' ')}*"
                )
                with st.expander(f"View: {record['query_text'][:50]}...", expanded=False):
                    st.markdown(record["response"])
        else:
            st.info("No previous questions yet. Ask your first doubt!")
