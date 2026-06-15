"""
gemini_helper.py — Reusable functions for Gemini API integration.

This module handles all interactions with Google's Gemini AI model.
Each function sends a structured prompt and returns the AI's response.
Uses the new 'google-genai' SDK (the old 'google-generativeai' is deprecated).
"""

import streamlit as st
from google import genai  # pyrefly: ignore[missing-module-attribute]
from utils.prompts import (
    topic_explainer_prompt,
    notes_summarizer_prompt,
    quiz_generator_prompt,
    flashcard_generator_prompt,
    doubt_solver_prompt,
)


def _get_client() -> genai.Client:
    """Return a configured Gemini client using the API key from Streamlit secrets."""
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except KeyError:
        st.error(
            "⚠️ Gemini API key not found! "
            "Please add `GEMINI_API_KEY` to your Streamlit secrets."
        )
        st.stop()
    return genai.Client(api_key=api_key)


def _generate(prompt: str) -> str:
    """Send a prompt to Gemini and return the response text."""
    client = _get_client()
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )
    return response.text


# ── Feature Functions ─────────────────────────────────────────────


def explain_topic(topic: str) -> str:
    """
    Explain an academic topic with simple language, real-world
    examples, key points, and a quick summary.
    """
    prompt = topic_explainer_prompt(topic)
    return _generate(prompt)


def summarize_notes(notes_text: str) -> str:
    """
    Summarize study notes into a short summary, important points,
    and exam-ready notes.
    """
    prompt = notes_summarizer_prompt(notes_text)
    return _generate(prompt)


def generate_quiz(topic: str, num_questions: int = 5,
                  difficulty: str = "Medium") -> str:
    """
    Generate an MCQ quiz with correct answers and explanations.
    """
    prompt = quiz_generator_prompt(topic, num_questions, difficulty)
    return _generate(prompt)


def generate_flashcards(topic: str, num_cards: int = 10) -> str:
    """
    Generate flashcards with question/answer pairs for a topic.
    """
    prompt = flashcard_generator_prompt(topic, num_cards)
    return _generate(prompt)


def solve_doubt(question: str) -> str:
    """
    Answer a student's academic doubt with explanation, example,
    and key takeaway.
    """
    prompt = doubt_solver_prompt(question)
    return _generate(prompt)
