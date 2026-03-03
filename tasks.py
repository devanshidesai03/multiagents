from crewai import Task
from agents import multi_purpose_agent

# Task 1: Hate Speech Detection
hate_speech_task = Task(
    description="""
Analyze the following text and determine if it contains hate speech.

Text:
"{input_text}"

Return JSON:
{
  "is_hate_speech": true/false,
  "reason": "short explanation",
  "toxicity_score": 0-10
}
""",
    expected_output="Structured JSON classification.",
    agent=multi_purpose_agent,
)

# Task 2: Book Review
book_review_task = Task(
    description="""
Write exactly 10 lines review of the following book:

Book Name:
"{input_text}"

Include summary, themes, writing style, and recommendation.
""",
    expected_output="10-line book review.",
    agent=multi_purpose_agent,
)

# Task 3: Word Meaning + Usage + Synonyms
word_meaning_task = Task(
    description="""
Explain the meaning of the following word:

Word:
"{input_text}"

Provide:
1. Clear definition (simple English)
2. Part of speech (noun/verb/adjective etc.)
3. three examples sentence
4. three synonyms

Return JSON:
{
  "definition": "...",
  "part_of_speech": "...",
  "example_sentence": ["...", "...", "..."],
  "synonyms": ["...", "...", "..."]
}
""",
    expected_output="Structured JSON vocabulary explanation.",
    agent=multi_purpose_agent,
)