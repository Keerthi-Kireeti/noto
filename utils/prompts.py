"""
prompts.py — AI prompt templates for Study Buddy features.

Each function returns a structured prompt string that is sent to the
Gemini model. Keep prompts clear and specific so the model returns
well-formatted, student-friendly responses.
"""


def topic_explainer_prompt(topic: str) -> str:
    """Prompt for explaining an academic topic."""
    return f"""You are an expert academic tutor. Explain the following topic
in a way that a college student can easily understand.

Topic: {topic}

Please structure your response EXACTLY as follows (use these exact headings):

## 📖 Simple Explanation
Provide a clear, easy-to-understand explanation of the topic.

## 🌍 Real-World Example
Give a practical, relatable real-world example.

## 🔑 Key Points
List 5-7 key points as bullet points.

## 📝 Quick Summary
Provide a 2-3 sentence summary of the entire topic.

Keep the language simple, use analogies where possible, and make it
engaging for students."""


def notes_summarizer_prompt(notes_text: str) -> str:
    """Prompt for summarizing study notes."""
    return f"""You are an expert academic summarizer. Summarize the following
study notes into a structured format that helps students prepare for exams.

Notes:
{notes_text}

Please structure your response EXACTLY as follows (use these exact headings):

## 📋 Short Summary
Provide a concise summary in 3-5 sentences.

## ⭐ Important Points
List the most important points as numbered items (at least 5).

## 📝 Exam Notes
Create brief, exam-ready notes that cover the essential concepts.
Use bullet points and keep them concise.

Make sure the summary captures all critical information while being
easy to review quickly before an exam."""


def quiz_generator_prompt(topic: str, num_questions: int = 5,
                          difficulty: str = "Medium") -> str:
    """Prompt for generating MCQ quizzes."""
    return f"""You are an expert quiz maker. Generate a multiple-choice quiz
on the following topic.

Topic: {topic}
Number of Questions: {num_questions}
Difficulty Level: {difficulty}

For EACH question, use this EXACT format:

### Question [number]
[Question text]

**A)** [Option A]
**B)** [Option B]
**C)** [Option C]
**D)** [Option D]

**✅ Correct Answer:** [Letter]) [Answer text]
**💡 Explanation:** [Brief explanation of why this is correct]

---

Make the questions educational and progressively challenging.
Ensure only ONE correct answer per question.
Cover different aspects of the topic."""


def flashcard_generator_prompt(topic: str, num_cards: int = 10) -> str:
    """Prompt for generating flashcards."""
    return f"""You are an expert flashcard creator. Generate flashcards for
the following topic that help students memorize key concepts.

Topic: {topic}
Number of Flashcards: {num_cards}

For EACH flashcard, use this EXACT format:

### Flashcard [number]
**Front (Question):** [A clear, concise question]
**Back (Answer):** [A brief, accurate answer in 1-3 sentences]

---

Guidelines:
- Cover the most important concepts of the topic.
- Keep questions specific and focused.
- Keep answers concise but complete.
- Progress from basic to advanced concepts.
- Include definitions, key facts, and important relationships."""


def doubt_solver_prompt(question: str) -> str:
    """Prompt for solving student doubts."""
    return f"""You are a friendly and knowledgeable academic tutor.
A student has the following doubt:

Question: {question}

Please structure your response EXACTLY as follows (use these exact headings):

## 💡 Explanation
Provide a clear and detailed explanation of the concept. Use simple
language that a student can easily understand.

## 📌 Example
Give a practical example to illustrate the concept. If applicable,
use a step-by-step walkthrough.

## 🎯 Key Takeaway
Summarize the answer in 1-2 simple sentences that the student
can remember easily.

Be encouraging and supportive in your tone. Use analogies where
they help clarify the concept."""
