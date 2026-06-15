"""
summarizer.py — Notes Summarizer page.

Students upload PDF or TXT files and receive a structured summary
with important points and exam-ready notes.
"""

import streamlit as st
from utils.gemini_helper import summarize_notes
from utils.pdf_reader import extract_text
from utils.db_helper import save_query, get_history


def render():
    """Render the Notes Summarizer page."""

    # ── Header ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="page-header">
            <h1>📝 Notes Summarizer</h1>
            <p>Upload your study notes (PDF or TXT) and get a concise summary,
            key points, and exam-ready notes.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Input Options ────────────────────────────────────────
    tab_upload, tab_paste = st.tabs(["📄 Upload File", "✏️ Paste Text"])

    notes_text = ""

    with tab_upload:
        uploaded_file = st.file_uploader(
            "Upload your notes",
            type=["pdf", "txt"],
            help="Supported formats: PDF, TXT",
            key="notes_uploader",
        )

        if uploaded_file:
            with st.spinner("📖 Reading file..."):
                notes_text = extract_text(uploaded_file)

            if notes_text and not notes_text.startswith("Error"):
                with st.expander("👁️ Preview Extracted Text", expanded=False):
                    st.text_area(
                        "Extracted text",
                        notes_text[:3000] + ("..." if len(notes_text) > 3000 else ""),
                        height=200,
                        disabled=True,
                    )
                st.success(
                    f"✅ Successfully extracted {len(notes_text):,} characters "
                    f"from **{uploaded_file.name}**"
                )
            else:
                st.error(notes_text)
                notes_text = ""

    with tab_paste:
        pasted_text = st.text_area(
            "Paste your notes here",
            placeholder="Paste your study notes, lecture content, or any text you want summarized...",
            height=250,
            key="notes_paste",
        )
        if pasted_text:
            notes_text = pasted_text

    # ── Summarize Button ─────────────────────────────────────
    if st.button("✨ Summarize Notes", use_container_width=True, type="primary"):
        if not notes_text:
            st.warning("⚠️ Please upload a file or paste some text first.")
            return

        if len(notes_text) < 50:
            st.warning("⚠️ The text is too short. Please provide more content.")
            return

        with st.spinner("🧠 Summarizing your notes..."):
            try:
                # Truncate very long texts to avoid API limits
                text_to_summarize = notes_text[:15000]
                response = summarize_notes(text_to_summarize)

                # Save to database
                preview = notes_text[:200] + "..."
                save_query("Notes Summarizer", preview, response)

                # Display result
                st.markdown("---")
                st.markdown(
                    """
                    <div class="result-header">
                        <h2>📋 Summary Results</h2>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(response)

                # Download buttons
                col1, col2 = st.columns(2)
                with col1:
                    st.download_button(
                        label="📥 Download Summary (TXT)",
                        data=response,
                        file_name="notes_summary.txt",
                        mime="text/plain",
                    )
                with col2:
                    st.download_button(
                        label="📥 Download Summary (MD)",
                        data=response,
                        file_name="notes_summary.md",
                        mime="text/markdown",
                    )

            except Exception as e:
                st.error(f"❌ Error summarizing notes: {e}")

    # ── History Section ──────────────────────────────────────
    st.markdown("---")
    with st.expander("📜 Previous Summaries", expanded=False):
        history = get_history(feature="Notes Summarizer", limit=5)
        if history:
            for record in history:
                st.markdown(
                    f"**Summary** — "
                    f"*{record['created_at'][:16].replace('T', ' ')}*"
                )
                with st.expander("View Summary", expanded=False):
                    st.markdown(record["response"])
        else:
            st.info("No previous summaries yet. Try summarizing some notes!")
