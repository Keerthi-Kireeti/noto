"""
topic_explainer.py — AI Topic Explainer page.

Students enter any academic topic and receive a structured
explanation with examples, key points, and a quick summary.
"""

import streamlit as st
from utils.gemini_helper import explain_topic
from utils.db_helper import save_query, get_history


def render():
    """Render the Topic Explainer page."""

    # ── Header ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="page-header">
            <h1>📖 AI Topic Explainer</h1>
            <p>Enter any topic and get a clear, student-friendly explanation
            with examples and key points.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Input Area ───────────────────────────────────────────
    col1, col2 = st.columns([3, 1])

    with col1:
        topic = st.text_input(
            "🔍 Enter a topic to explore",
            placeholder="e.g., Operating Systems, Quantum Physics, Photosynthesis...",
            key="topic_input",
        )

    with col2:
        st.markdown("<div style='height: 28px'></div>", unsafe_allow_html=True)
        explain_btn = st.button("🚀 Explain", use_container_width=True, type="primary")

    # ── Quick Suggestions ────────────────────────────────────
    st.markdown("**💡 Quick suggestions:**")
    suggestion_cols = st.columns(5)
    suggestions = [
        "Data Structures",
        "Machine Learning",
        "Photosynthesis",
        "Quantum Computing",
        "Blockchain",
    ]

    selected_suggestion = None
    for i, suggestion in enumerate(suggestions):
        with suggestion_cols[i]:
            if st.button(suggestion, key=f"sugg_{i}", use_container_width=True):
                selected_suggestion = suggestion

    # Use suggestion if clicked
    active_topic = selected_suggestion if selected_suggestion else topic

    # ── Generate Explanation ─────────────────────────────────
    if explain_btn or selected_suggestion:
        if not active_topic:
            st.warning("⚠️ Please enter a topic first.")
            return

        with st.spinner("🧠 Generating explanation..."):
            try:
                response = explain_topic(active_topic)

                # Save to database
                save_query("Topic Explainer", active_topic, response)

                # Display result
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="result-header">
                        <h2>📚 {active_topic}</h2>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(response)

                # Download button
                st.download_button(
                    label="📥 Download Explanation",
                    data=response,
                    file_name=f"{active_topic.replace(' ', '_')}_explanation.txt",
                    mime="text/plain",
                )

            except Exception as e:
                st.error(f"❌ Error generating explanation: {e}")

    # ── History Section ──────────────────────────────────────
    st.markdown("---")
    with st.expander("📜 Previous Explanations", expanded=False):
        history = get_history(feature="Topic Explainer", limit=5)
        if history:
            for record in history:
                st.markdown(
                    f"**{record['query_text']}** — "
                    f"*{record['created_at'][:16].replace('T', ' ')}*"
                )
                with st.expander(f"View: {record['query_text']}", expanded=False):
                    st.markdown(record["response"])
        else:
            st.info("No previous explanations yet. Try explaining a topic!")
