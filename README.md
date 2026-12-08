# 📚 Study Guide Generator

### AI-Powered Automatic Study Material Generation System

## 1\. Project Overview

The **Study Guide Generator** is an AI-powered educational web application designed to simplify and improve the learning process for students. It automatically converts lecture notes, syllabus content, and educational PDF documents into structured study materials using Generative Artificial Intelligence.

Students often spend a considerable amount of time preparing notes, identifying important topics, creating practice questions, and organizing their study schedules. This application aims to reduce that effort by automating the preparation of essential learning resources.

Users can upload a lecture PDF (up to 15 pages) or directly paste their syllabus or study content into the application. The system extracts and analyzes the provided content using the Groq API and generates:

- Concise summary notes.
- 20 multiple-choice questions (MCQs).
- 5 short-answer questions with model answers.
- A glossary of important terms and definitions.
- A recommended study order.
- Learning materials based on the selected difficulty level.

The application provides a simple and interactive interface developed using Streamlit, allowing students to generate and access study materials without requiring advanced technical knowledge.

## 2\. Problem Statement

Students frequently face difficulties when preparing for examinations, particularly when dealing with large lecture notes, lengthy PDF documents, and extensive syllabus content.

Some common challenges include:

- Preparing concise notes from lengthy study materials.
- Identifying important concepts and topics.
- Creating sufficient practice questions for examination preparation.
- Understanding unfamiliar technical terminology.
- Organizing topics into an effective learning sequence.
- Adjusting study materials according to individual knowledge levels.
- Spending excessive time manually preparing revision materials.

Traditional study preparation requires students to perform these tasks individually, which can be time-consuming and inefficient.

Therefore, an automated system is needed to analyze educational content and generate organized, personalized study resources.

---

## 3\. Proposed Solution

The Study Guide Generator provides an AI-based solution that automatically transforms educational content into useful learning materials.

The application accepts input through two methods:

1. **PDF Upload:** Students can upload lecture notes or educational PDF documents.
2. **Text Input:** Students can paste syllabus content, lecture notes, or other educational text directly.

After receiving the input, the application processes the content and sends it to a Large Language Model through the Groq API.

The AI analyzes the content and generates structured educational resources based on the selected difficulty level.

The generated resources are displayed in separate sections within the Streamlit interface, making them easy to navigate and study.

---

## 4\. Project Objectives

The primary objectives of this project are:

1. To automate the generation of study materials using Generative AI.
2. To extract educational content from PDF documents.
3. To generate concise and understandable summary notes.
4. To create practice MCQs with four options, correct answers, and explanations.
5. To generate short-answer questions with model answers.
6. To identify important terms and generate a glossary.
7. To recommend an organized sequence for studying topics.
8. To provide different levels of question complexity.
9. To reduce the time required for manual study preparation.
10. To develop a simple and user-friendly educational application.

---

## 5\. Key Features

### 5.1 PDF Upload

- Allows users to upload educational PDF documents.
- Extracts text from uploaded PDF files using the pypdf library.
- Supports lecture notes and study materials up to 15 pages.
- Extracted text is used as input for AI-based content generation.

### 5.2 Direct Text Input

- Allows users to paste syllabus content or lecture notes.
- Provides an alternative to uploading PDF documents.
- Processes the supplied text as educational input.

### 5.3 AI-Generated Summary Notes

The application generates concise notes from the provided content.

The summary aims to:

- Highlight important concepts.
- Explain key topics in a simplified manner.
- Remove unnecessary repetition.
- Make revision easier.
- Organize information into readable study notes.

### 5.4 Multiple-Choice Question Generation

The application generates exactly **20 MCQs** based on the provided educational content.

Each MCQ contains:

- Question statement.
- Four answer options.
- Correct answer.
- Explanation of the correct answer.

The questions are intended to help students evaluate their understanding and practice important concepts.

### 5.5 Short-Answer Question Generation

The application generates exactly **5 short-answer questions**.

Each question includes a model answer to help students understand how important concepts can be explained in an examination.

### 5.6 Glossary Generation

The glossary identifies important technical terms and concepts from the supplied content.

It includes:

- Key terminology.
- Definitions.
- Important subject-specific concepts.

This helps students understand unfamiliar terms and revise important definitions.

### 5.7 Suggested Study Order

The application recommends a logical sequence for studying the topics.

This helps students:

- Identify which topics to study first.
- Understand the relationship between concepts.
- Follow a structured learning approach.
- Organize their preparation more effectively.

### 5.8 Difficulty Level Selection

Users can select one of three difficulty levels:

**Beginner**

- Focuses on fundamental concepts.
- Uses simpler explanations.
- Generates questions that test basic understanding.

**Intermediate**

- Focuses on conceptual understanding.
- Includes application-based questions.
- Requires students to connect related concepts.

**Advanced**

- Focuses on deeper conceptual understanding.
- Includes more complex and analytical questions.
- Encourages critical thinking and problem-solving.

The selected difficulty level is included in the AI generation instructions to influence the complexity of the generated materials.

### 5.9 Interactive Streamlit Interface

The application uses Streamlit to provide an accessible web interface.

Generated content is organized into separate tabs:

- Summary
- MCQs
- Short Answers
- Glossary
- Study Order

This organization makes it easier for students to access individual sections.

---

## 6\. Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Main programming language |
| Streamlit | Development of the interactive web application |
| Groq API | AI-powered content generation |
| Large Language Model | Understanding content and generating study materials |
| pypdf | Extracting text from PDF documents |
| python-dotenv | Managing API credentials and environment variables |
| JSON | Structuring and validating AI-generated responses |

### Technology Description

**Python**

Python is used to develop the main application logic, process uploaded content, communicate with the AI API, and manage generated study materials.

**Streamlit**

Streamlit is a Python framework used to create the web-based user interface. It allows users to upload PDFs, enter text, select difficulty levels, and view generated results.

**Groq API**

The Groq API provides access to Large Language Models that analyze educational content and generate structured study materials.

**pypdf**

The pypdf library extracts text from uploaded PDF documents so that the extracted content can be processed by the AI model.

**python-dotenv**

The python-dotenv library loads environment variables from the `.env` file, allowing API credentials to be managed separately from application code.

**JSON**

JSON is used to structure the AI response into predefined sections such as summaries, MCQs, short-answer questions, glossary entries, and study order.

---

## 7\. System Architecture

The application follows a simple processing architecture.

### Overall Workflow

``` text
             STUDENT
                |
                v
       Streamlit Web Interface
                |
                v
        Select Input Method
                |
        +-------+-------+
        |               |
        v               v
    Upload PDF       Paste Text
        |               |
        v               |
   PDF Text Extraction  |
        |               |
        +-------+-------+
                |
                v
        Extracted Text
                |
                v
       Select Difficulty
                |
                v
        Prepare AI Prompt
                |
                v
           Groq API
                |
                v
       Large Language Model
                |
                v
       Structured JSON Output
                |
                v
       JSON Parsing and
          Validation
                |
                v
       Display Study Materials
                |
       +--------+--------+
       |        |        |
       v        v        v
    Summary   MCQs   Short Answers
                |
          +-----+-----+
          |           |
          v           v
       Glossary   Study Order
```

### Workflow Explanation

**Step 1: User Input**

The student provides educational content by uploading a PDF document or pasting text.

**Step 2: Content Extraction**

If the input is a PDF, the application extracts its text using pypdf. If the user provides text directly, the content is used as the input.

**Step 3: Difficulty Selection**

The user selects Beginner, Intermediate, or Advanced difficulty.

**Step 4: Prompt Preparation**

The application prepares an AI prompt containing the extracted educational content, selected difficulty level, and required output structure.

**Step 5: AI Processing**

The prepared prompt is sent to the Groq API. The selected Large Language Model analyzes the content and generates the requested study resources.

**Step 6: Structured Response**

The AI response is requested in JSON format so that the application can process individual sections separately.

**Step 7: Response Validation**

The application parses the JSON response and checks the required sections, question counts, answer options, and correct answers.

**Step 8: Result Display**

The generated materials are stored in Streamlit session state and displayed in separate tabs.

---

## 8\. Project Structure

``` text
Study-Guide-Generator/
│
├── app.py
│
├── .env
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── venv/
```

### File Description

| File / Folder | Description |
| --- | --- |
| `app.py` | Contains the main application logic and Streamlit interface |
| `.env` | Stores the Groq API key and model configuration |
| `requirements.txt` | Contains the Python package dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Specifies files and folders excluded from Git |
| `venv/` | Contains the project's Python virtual environment |

---

## 9\. Installation and Setup

Follow these steps to install and run the application locally.

### Prerequisites

Make sure the following are installed:

- Python 3.10 or later.
- pip package manager.
- Git (optional, for cloning the repository).
- Groq API account and API key.
- A code editor such as Visual Studio Code.

### Step 1: Clone the Repository

``` bash
git clone <your-repository-url>
```

Move into the project directory:

``` bash
cd Study-Guide-Generator
```

### Step 2: Create a Virtual Environment

``` bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

``` cmd
venv\Scripts\activate
```

### Step 4: Install Dependencies

Install the required packages:

``` bash
python -m pip install -r requirements.txt
```

If you do not have a requirements file yet, install the packages individually:

``` bash
python -m pip install streamlit groq pypdf python-dotenv pandas reportlab
```

### Step 5: Configure the Environment Variables

Create a `.env` file in the root project directory.

Add the following configuration:

``` env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

Replace `your_groq_api_key` with your actual Groq API key.

Groq API keys can be obtained from:

https://console.groq.com/

The configured model must be available to your Groq account and support the response format used by the application.

### Step 6: Run the Application

Execute the following command:

``` bash
python -m streamlit run app.py
```

Streamlit will start the local application.

Open the following address in your browser if it does not open automatically:

``` text
http://localhost:8501
```

---

## 10\. Application Usage

### Step 1: Open the Application

Run the application using Streamlit and open the local web address.

### Step 2: Provide Educational Content

Choose one of the available input methods:

- Upload a lecture PDF.
- Paste syllabus or lecture content.

### Step 3: Select Difficulty

Choose the required difficulty level:

- Beginner
- Intermediate
- Advanced

### Step 4: Generate Study Materials

Click the study-pack generation button to begin AI processing.

### Step 5: View Generated Results

After successful generation, the application displays the generated materials in separate tabs.

**Summary:** Read the concise notes generated from the input.

**MCQs:** Practice the 20 generated multiple-choice questions and review their answers and explanations.

**Short Answers:** Review the five questions and their model answers.

**Glossary:** Learn important terminology and definitions.

**Study Order:** Follow the recommended sequence for studying the topics.

---

## 11\. API Integration

The application uses the Groq API to communicate with a Large Language Model.

The API receives a prompt containing:

- Educational content.
- Selected difficulty level.
- Required number of questions.
- Expected output sections.
- JSON response requirements.

The model processes the input and returns the generated study materials.

### API Configuration

The application uses the Groq Python client.

The API credentials are loaded through python-dotenv, which helps keep sensitive information outside the main Python source code.

### Structured Response Handling

The application requests a JSON-formatted response.

The generated response is parsed using Python's JSON module.

The application validates the expected sections and checks that:

- Exactly 20 MCQs are generated.
- Each MCQ contains four options.
- Each MCQ has a valid correct answer.
- Exactly 5 short-answer questions are generated.
- Required study-material sections are present.

This validation helps prevent incomplete or incorrectly structured AI responses from being displayed as a successful study pack.

---

## 12\. Environment Configuration and Security

The Groq API key is a sensitive credential and should not be included directly in the source code.

The project uses a `.env` file for API configuration.

Example:

``` env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

The `.env` file should be added to `.gitignore`.

Example `.gitignore`:

``` text
venv/
.env
__pycache__/
*.pyc
.streamlit/secrets.toml
```

Do not commit API keys, passwords, or other sensitive credentials to a public repository.

---

## 13\. Advantages

- Reduces the time required to prepare study materials.
- Automates the creation of revision notes.
- Provides practice questions for examination preparation.
- Helps students understand important terminology.
- Organizes learning content into structured sections.
- Supports multiple difficulty levels.
- Accepts both PDF and text-based educational content.
- Provides an accessible interface without requiring command-line interaction for normal use.
- Uses Generative AI to transform unstructured educational content into structured learning resources.

---

## 14\. Limitations

- The quality of generated materials depends on the quality and completeness of the input content.
- AI-generated answers may occasionally contain inaccuracies and should be verified against reliable learning materials.
- PDF text extraction may not work correctly for scanned documents without OCR.
- The application currently supports PDF input up to 15 pages.
- API usage is subject to Groq account limits and model availability.
- Very large or complex input documents may affect generation time and response quality.
- JSON generation can occasionally fail or return invalid structures, so response validation and error handling are important.

---

## 15\. Future Enhancements

The following improvements can extend the functionality of the Study Guide Generator.

### 15.1 PDF Study Guide Download

Generate a downloadable PDF containing all generated study materials, including:

- Summary notes.
- MCQs with correct answers and explanations.
- Short-answer questions.
- Glossary.
- Suggested study order.

### 15.2 MCQ CSV Export

Allow students to download generated multiple-choice questions as a CSV file for offline practice and further analysis.

### 15.3 Interactive Quiz System

Introduce an interactive quiz mode where students can:

- Attempt generated MCQs.
- Select answers.
- Submit their responses.
- View their scores.
- Review correct answers.
- Identify topics that require additional study.

### 15.4 User Authentication

Introduce student accounts so that users can securely access their saved study materials.

### 15.5 Study History

Maintain a history of previously generated study guides so students can revisit their learning resources.

### 15.6 Additional File Format Support

Extend input support to include:

- DOCX documents.
- TXT files.
- PPTX presentations.

### 15.7 Improved Content Customization

Allow users to customize:

- Number of questions.
- Topic-wise question generation.
- Summary length.
- Question types.
- Study-material format.

### 15.8 OCR Support

Integrate Optical Character Recognition (OCR) to extract text from scanned PDFs and image-based lecture notes.

---

## 16\. Expected Outcome

The expected outcome of this project is a functional AI-powered study material generation platform that transforms educational content into organized and useful learning resources.

Students can provide lecture notes or syllabus content and receive concise summaries, practice MCQs, short-answer questions, glossary entries, and a suggested study sequence.

The application aims to make examination preparation more organized, efficient, and accessible through the use of Generative AI.

---

## 17\. Conclusion

The **Study Guide Generator** demonstrates how Generative Artificial Intelligence can be applied to improve educational processes.

By integrating Python, Streamlit, PDF text extraction, and the Groq API, the application automates several time-consuming study preparation activities.

It converts educational content into structured learning materials and provides different difficulty levels to support students with varying levels of understanding.

The project can be further developed into a complete personalized learning platform by introducing downloadable study guides, interactive quizzes, user accounts, and learning progress tracking.

---

## 18\. Author

**Project Name:** Study Guide Generator

**Project Type:** AI-Based Educational Application

**Programming Language:** Python

**Framework:** Streamlit

**AI Integration:** Groq API

**Primary Objective:** Automated generation of study materials using Generative AI.

---

*Developed as an educational project to demonstrate the practical application of Large Language Models in automated study material generation.*
=======
# study-guide-generator
AI-powered Study Guide Generator using Python, Streamlit and Groq API
