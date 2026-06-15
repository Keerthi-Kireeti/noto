"""
flashcards.py — Flashcard Generator page.

Students enter a topic and receive auto-generated flashcards
with question/answer pairs, rendered as interactive flip cards.
"""

import streamlit as st
from utils.gemini_helper import generate_flashcards
from utils.db_helper import save_query, get_history
import re


def _parse_flashcards(response_text: str) -> list[dict]:
    """
    Parse the AI response into a list of flashcard dicts.

    Each dict has 'front' (question) and 'back' (answer) keys.
    """
    cards = []

    # Pattern to match front/back pairs
    front_pattern = re.compile(
        r"\*\*Front\s*\(Question\)\s*:\*\*\s*(.+?)(?:\n|$)", re.IGNORECASE
    )
    back_pattern = re.compile(
        r"\*\*Back\s*\(Answer\)\s*:\*\*\s*(.+?)(?:\n|$)", re.IGNORECASE
    )

    fronts = front_pattern.findall(response_text)
    backs = back_pattern.findall(response_text)

    for front, back in zip(fronts, backs):
        cards.append({"front": front.strip(), "back": back.strip()})

    return cards


def render():
    """Render the Flashcards page."""

    # ── Header ───────────────────────────────────────────────
    st.markdown(
        """
        <div class="page-header">
            <h1>🃏 Flashcard Generator</h1>
            <p>Generate study flashcards for any topic. Click to flip
            and reveal answers!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Flashcard CSS ────────────────────────────────────────
    st.markdown(
        """
        <style>
        .flashcard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1.2rem;
            margin-top: 1rem;
        }
        .flashcard {
            perspective: 1000px;
            height: 200px;
            cursor: pointer;
        }
        .flashcard-inner {
            position: relative;
            width: 100%;
            height: 100%;
            transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
            transform-style: preserve-3d;
        }
        .flashcard:hover .flashcard-inner {
            transform: rotateY(180deg);
        }
        .flashcard-front, .flashcard-back {
            position: absolute;
            width: 100%;
            height: 100%;
            backface-visibility: hidden;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 1.5rem;
            text-align: center;
            font-size: 0.95rem;
            line-height: 1.5;
            box-shadow: 0 4px 24px rgba(102, 126, 234, 0.18);
        }
        .flashcard-front {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: 600;
        }
        .flashcard-back {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            transform: rotateY(180deg);
        }
        .flashcard-number {
            position: absolute;
            top: 10px;
            left: 14px;
            font-size: 0.75rem;
            opacity: 0.7;
        }
        .flashcard-hint {
            position: absolute;
            bottom: 10px;
            font-size: 0.7rem;
            opacity: 0.6;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # ── Input Area ───────────────────────────────────────────
    col1, col2 = st.columns([3, 1])

    with col1:
        topic = st.text_input(
            "🔍 Enter a topic for flashcards",
            placeholder="e.g., Python Data Types, Human Anatomy, Civil Rights...",
            key="fc_topic",
        )

    with col2:
        num_cards = st.selectbox(
            "📊 Number of Cards",
            options=[5, 8, 10, 15],
            index=2,
            key="fc_count",
        )

    # ── Quick Topics ─────────────────────────────────────────
    st.markdown("**💡 Try these topics:**")
    topic_cols = st.columns(5)
    quick_topics = [
        "Python Basics",
        "Human Body",
        "Solar System",
        "World Capitals",
        "Chemistry Elements",
    ]

    selected_topic = None
    for i, qt in enumerate(quick_topics):
        with topic_cols[i]:
            if st.button(qt, key=f"fc_qt_{i}", use_container_width=True):
                selected_topic = qt

    active_topic = selected_topic if selected_topic else topic

    # ── Generate Flashcards ──────────────────────────────────
    generate_btn = st.button(
        "🃏 Generate Flashcards", use_container_width=True, type="primary"
    )

    if generate_btn or selected_topic:
        if not active_topic:
            st.warning("⚠️ Please enter a topic first.")
            return

        with st.spinner(f"🧠 Creating {num_cards} flashcards for **{active_topic}**..."):
            try:
                response = generate_flashcards(active_topic, num_cards)

                # Save to database
                save_query("Flashcards", active_topic, response)

                # Parse flashcards
                cards = _parse_flashcards(response)

                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="result-header">
                        <h2>🃏 Flashcards: {active_topic}</h2>
                        <p>Hover over a card to reveal the answer!</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if cards:
                    # Render interactive flashcard grid
                    cards_html = '<div class="flashcard-grid">'
                    for i, card in enumerate(cards, 1):
                        cards_html += f"""
                        <div class="flashcard">
                            <div class="flashcard-inner">
                                <div class="flashcard-front">
                                    <span class="flashcard-number">#{i}</span>
                                    {card['front']}
                                    <span class="flashcard-hint">Hover to flip →</span>
                                </div>
                                <div class="flashcard-back">
                                    <span class="flashcard-number">#{i}</span>
                                    {card['back']}
                                </div>
                            </div>
                        </div>
                        """
                    cards_html += "</div>"
                    st.markdown(cards_html, unsafe_allow_html=True)
                else:
                    # Fallback: show raw response
                    st.markdown(response)

                # Download
                st.markdown("")
                st.download_button(
                    label="📥 Download Flashcards",
                    data=response,
                    file_name=f"{active_topic.replace(' ', '_')}_flashcards.txt",
                    mime="text/plain",
                )

            except Exception as e:
                st.error(f"❌ Error generating flashcards: {e}")

    # ── History Section ──────────────────────────────────────
    st.markdown("---")
    with st.expander("📜 Previous Flashcard Sets", expanded=False):
        history = get_history(feature="Flashcards", limit=5)
        if history:
            for record in history:
                st.markdown(
                    f"**{record['query_text']}** — "
                    f"*{record['created_at'][:16].replace('T', ' ')}*"
                )
                with st.expander(f"View: {record['query_text']}", expanded=False):
                    st.markdown(record["response"])
        else:
            st.info("No previous flashcard sets yet. Generate some flashcards!")
