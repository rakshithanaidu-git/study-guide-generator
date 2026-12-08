
import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from groq import Groq
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Study Guide Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Study Guide Generator")
st.write("Upload your lecture PDF or paste your syllabus content.")

# Difficulty selection
difficulty = st.selectbox(
    "Select difficulty level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Input method
input_method = st.radio(
    "Choose your input method",
    ["Upload PDF", "Paste text"]
)

lecture_text = ""

# PDF upload
if input_method == "Upload PDF":

    uploaded_file = st.file_uploader(
        "Upload your lecture PDF",
        type=["pdf"]
    )

    if uploaded_file:
        try:
            pdf = PdfReader(BytesIO(uploaded_file.getvalue()))

            if len(pdf.pages) > 15:
                st.warning(
                    "Please upload a PDF with no more than 15 pages."
                )
            else:
                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        lecture_text += page_text + "\n"

                if lecture_text.strip():
                    st.success("PDF text extracted successfully!")

                    with st.expander("View extracted text"):
                        st.text(lecture_text)

                else:
                    st.warning(
                        "No readable text found in this PDF. "
                        "It may be a scanned document."
                    )

        except Exception as e:
            st.error(f"PDF error: {e}")

# Text input
else:
    lecture_text = st.text_area(
        "Paste your lecture notes or syllabus here",
        height=250
    )


# ==========================================
# GROQ AI STUDY PACK GENERATOR
# ==========================================

def generate_study_pack(lecture_text, difficulty):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = f"""
You are an expert educational assistant.

Create a complete study pack using the lecture content.

SELECTED DIFFICULTY: {difficulty}

DIFFICULTY RULES:

Beginner:
- Use simple language.
- Focus on basic concepts and definitions.
- Create straightforward questions.

Intermediate:
- Test conceptual understanding.
- Include application-based questions.
- Require some reasoning.

Advanced:
- Test critical thinking.
- Include complex application questions.
- Require analytical reasoning.

REQUIRED CONTENT:

1. A concise and complete lecture summary.
2. EXACTLY 20 multiple-choice questions.
3. Each MCQ must contain exactly four options: A, B, C, D.
4. Each MCQ must have one correct answer.
5. Include an explanation for every MCQ.
6. EXACTLY 5 short-answer questions.
7. Provide a model answer for each short-answer question.
8. A glossary of important terms and definitions.
9. A logical suggested study order.

Return a JSON object with this structure:

{{
    "summary": "Lecture summary",

    "mcqs": [
        {{
            "question": "Question text",
            "options": {{
                "A": "Option A",
                "B": "Option B",
                "C": "Option C",
                "D": "Option D"
            }},
            "answer": "A",
            "explanation": "Explanation"
        }}
    ],

    "short_questions": [
        {{
            "question": "Question text",
            "answer": "Model answer"
        }}
    ],

    "glossary": [
        {{
            "term": "Important term",
            "definition": "Definition"
        }}
    ],

    "study_order": [
        {{
            "step": 1,
            "topic": "Topic name",
            "reason": "Reason for studying this topic"
        }}
    ]
}}

IMPORTANT:
- Return only valid JSON.
- Do not use Markdown code fences.
- Do not add text outside the JSON.
- Generate exactly 20 MCQs.
- Generate exactly 5 short-answer questions.
- Use information supported by the lecture.
- Do not invent unsupported facts.

LECTURE CONTENT:

{lecture_text[:18000]}
"""

    response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b"),

    messages=[
        {
            "role": "system",
            "content": """
            You are a JSON generator.
            Return syntactically valid JSON only.
            Every object key must be followed by a colon.
            Every string must use double quotes.
            Never omit commas between properties.
            Never add comments or trailing commas.
            """
        },
        {
            "role": "user",
            "content": prompt
        }
    ],

    temperature=0.1,
    max_tokens=12000,
    response_format={"type": "json_object"}
)
    result = response.choices[0].message.content

    if not result:
        raise ValueError("Groq returned an empty response.")

    # Parse JSON
    try:
        data = json.loads(result)

    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON returned by Groq: {e}. "
            "Try a shorter lecture."
        )

    # Validate required sections
    required_keys = [
        "summary",
        "mcqs",
        "short_questions",
        "glossary",
        "study_order"
    ]

    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing section: {key}")

    # Validate question counts
    if len(data["mcqs"]) != 20:
        raise ValueError(
            f"Expected 20 MCQs, received {len(data['mcqs'])}."
        )

    if len(data["short_questions"]) != 5:
        raise ValueError(
            "Expected 5 short-answer questions, "
            f"received {len(data['short_questions'])}."
        )

    # Validate MCQs
    for index, question in enumerate(data["mcqs"], start=1):

        if set(question["options"].keys()) != {
            "A", "B", "C", "D"
        }:
            raise ValueError(
                f"MCQ {index} must have four options."
            )

        if question["answer"] not in ["A", "B", "C", "D"]:
            raise ValueError(
                f"MCQ {index} has an invalid answer."
            )

        if not question.get("explanation"):
            raise ValueError(
                f"MCQ {index} is missing its explanation."
            )

    return data


# ==========================================
# GENERATE COMPLETE STUDY PACK
# ==========================================

st.divider()

st.subheader("🤖 Generate Complete Study Pack")

if st.button(
    "Generate Complete Study Pack",
    type="primary"
):

    if not lecture_text.strip():

        st.warning(
            "Please upload a PDF or paste lecture content."
        )

    elif not os.getenv("GROQ_API_KEY"):

        st.error(
            "Groq API key not found. Check your .env file."
        )

    else:

        try:

            with st.spinner(
                "Groq AI is generating your complete study pack..."
            ):

                study_pack = generate_study_pack(
                    lecture_text,
                    difficulty
                )

                st.session_state["study_pack"] = study_pack

            st.success(
                "Your complete study pack is ready!"
            )

        except Exception as e:

            st.error(f"Generation error: {e}")


# ==========================================
# DISPLAY COMPLETE STUDY PACK
# ==========================================

if "study_pack" in st.session_state:

    data = st.session_state["study_pack"]

    st.divider()

    st.title("📚 Your Complete Study Pack")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Summary",
        "20 MCQs",
        "Short Answers",
        "Glossary",
        "Study Order"
    ])

    # SUMMARY
    with tab1:

        st.subheader("📖 Lecture Summary")

        st.write(data["summary"])

    # MCQS
    with tab2:

        st.subheader("📝 Practice MCQs")

        st.write(
            f"Total questions: {len(data['mcqs'])}"
        )

        for i, mcq in enumerate(
            data["mcqs"],
            start=1
        ):

            st.markdown(f"### Question {i}")

            st.write(mcq["question"])

            for option, value in mcq["options"].items():

                st.write(f"**{option}.** {value}")

            with st.expander(
                "Show answer and explanation"
            ):

                st.success(
                    f"Correct answer: {mcq['answer']}"
                )

                st.write(mcq["explanation"])

            st.divider()

    # SHORT ANSWERS
    with tab3:

        st.subheader("✍️ Short-Answer Questions")

        for i, question in enumerate(
            data["short_questions"],
            start=1
        ):

            st.markdown(f"### Question {i}")

            st.write(question["question"])

            with st.expander("Show model answer"):

                st.write(question["answer"])

    # GLOSSARY
    with tab4:

        st.subheader("📚 Key Terms Glossary")

        for item in data["glossary"]:

            st.markdown(f"**{item['term']}**")

            st.write(item["definition"])

            st.divider()

    # STUDY ORDER
    with tab5:

        st.subheader("🎯 Suggested Study Order")

        for item in data["study_order"]:

            st.markdown(
                f"### Step {item['step']}: {item['topic']}"
            )

            st.write(item["reason"])

            st.divider()

    st.success(
        "All sections of your study pack have been generated!"
    )


# Footer
st.divider()

st.caption(
    "Study Guide Generator | Powered by Groq AI"
)
