# 🎙️ Voice-Based Concept Understanding Analyser (VBCUA)

An AI-powered web application that evaluates how effectively a user understands
and explains conceptual topics through spoken communication. VBCUA combines
speech-to-text transcription, semantic similarity analysis, audio feature
extraction, and intelligent scoring to assess both **conceptual understanding**
and **speech fluency**.

---

## 📌 Table of Contents
1. [Project Summary](#-project-summary)
2. [Objectives](#-objectives)
3. [Features](#-features)
4. [Technologies Used](#-technologies-used)
5. [Project Flow](#-project-flow)
6. [Project Structure](#-project-structure)
7. [Installation](#-installation)
8. [Usage](#-usage)
9. [Future Scope](#-future-scope)
10. [References](#-references)

---

## 📖 Project Summary

The **Voice-Based Concept Understanding Analyser (VBCUA)** is an AI-powered web
application designed to evaluate how effectively users understand and explain
conceptual topics through spoken communication. The platform combines
speech-to-text transcription, semantic similarity analysis, audio feature
extraction, and intelligent scoring mechanisms to assess both the quality of
conceptual understanding and the fluency of speech delivery.

Built using **Streamlit** and **Python**, the application delivers a
responsive, interactive, and modular architecture that supports waveform
visualization, automated evaluation, downloadable PDF reports, and structured
feedback generation. It integrates multiple AI and audio-processing modules
into a unified educational assessment environment suitable for students,
educators, trainers, and researchers.

---

## 🎯 Objectives

- Automatically transcribe a user's spoken explanation of a concept.
- Measure how semantically close the explanation is to a reference/expected
  answer using embedding-based similarity.
- Analyse speech fluency indicators such as filler-word usage, pause ratio,
  and energy levels.
- Generate a composite **Conceptual Understanding Score** and qualitative
  feedback (Strong / Moderate / Poor Understanding).
- Present results on an interactive dashboard and allow export as a PDF
  report for future review or academic assessment.

---

## ✨ Features

- 🎤 **Audio Upload & Transcription** – Upload a spoken explanation; transcribed
  automatically using OpenAI Whisper.
- 🧠 **Semantic Similarity Scoring** – Compares transcribed speech to a
  reference concept using Sentence-BERT embeddings.
- 🗣️ **Speech Fluency Analysis** – Detects filler words ("um", "like", "uh"),
  pause ratio, and RMS energy using Librosa.
- 📊 **Interactive Dashboard** – Displays transcription, similarity score,
  filler-word statistics, and waveform visualization in real time.
- 📄 **Automated PDF Reports** – Generates a downloadable report with
  waveform images, evaluation metrics, and AI-generated feedback.
- 🧩 **Modular Architecture** – Each processing stage (STT, NLP, audio
  analysis, scoring, reporting) is a separate, testable module.

---

## 🛠️ Technologies Used

| Category | Tools / Libraries |
|---|---|
| Programming Language | Python (Programming Language) |
| Web App Framework | Streamlit |
| Generative AI / NLP | Transformers, Sentence-BERT, Generative Artificial Intelligence |
| Speech-to-Text | OpenAI Whisper |
| Deep Learning | Torch (Machine Learning) |
| Audio Processing | Sound Tools, Librosa |
| NLP Analysis | NLTK (NLP Analysis), Sentiment Analysis, TextBlob |
| Visualization | Matplotlib (Python Package) |
| Report Generation | PDF Generation (fpdf2) |
| Testing | Pytest |

---

## 🔄 Project Flow

```
Audio Upload → Speech-to-Text → Semantic Analysis → Audio Feature Analysis
             → Score Calculation → Feedback Generation → Report Generation
```

See the full visual diagram at [`docs/Project_Flow.png`](docs/Project_Flow.png).

---

## 📁 Project Structure

```
VBCUA/
│
├── app.py                     # Main Streamlit application entry point
│
├── modules/                   # Core AI/ML processing modules
│   ├── speech_to_text.py      # Whisper-based transcription
│   ├── semantic_analysis.py   # Sentence-BERT similarity scoring
│   ├── audio_features.py      # Librosa-based fluency & waveform analysis
│   ├── scoring.py             # Score aggregation logic
│   ├── feedback_generator.py  # Qualitative feedback generation
│   └── report_generator.py    # PDF report generation
│
├── ui/                        # Streamlit UI components
│   └── dashboard.py
│
├── utils/                     # Helper / utility functions
│   └── helpers.py
│
├── docs/                      # Documentation & diagrams
│   ├── Project_Flow.png
│   └── Final_Documentation.md
│
├── assets/                    # Static assets (logos, icons, sample images)
│
├── tests/                     # Unit tests for each module
│   ├── test_speech_to_text.py
│   ├── test_semantic_analysis.py
│   └── test_scoring.py
│
├── data/
│   ├── sample_audio/          # Sample audio clips for testing
│   └── reference_concepts/    # Reference explanations for comparison
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- [FFmpeg](https://ffmpeg.org/download.html) installed and added to PATH
  (required by Whisper for audio decoding)
- Git
- (Recommended) A virtual environment tool such as `venv` or `conda`
- At least 4 GB free disk space (for model downloads: Whisper + Sentence-BERT)

### Step-by-step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/VBCUA.git
   cd VBCUA
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install FFmpeg** (required by Whisper)
   ```bash
   # Windows (using Chocolatey)
   choco install ffmpeg

   # macOS (using Homebrew)
   brew install ffmpeg

   # Linux (Debian/Ubuntu)
   sudo apt update && sudo apt install ffmpeg
   ```

4. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Download NLTK data (first run only)**
   ```bash
   python -m nltk.downloader punkt stopwords
   ```

6. **Run the application**
   ```bash
   streamlit run app.py
   ```

7. **Open in browser**
   The app will automatically open at `http://localhost:8501`. If not,
   open the URL manually.

---

## ▶️ Usage

1. Launch the app and select a concept/topic from the reference list.
2. Upload or record an audio explanation of that concept.
3. Click **Analyse** to run transcription, semantic comparison, and
   fluency analysis.
4. Review the generated score, feedback, and waveform on the dashboard.
5. Download the PDF report for record-keeping or academic submission.

---

## 🚀 Future Scope

- Support for multiple languages beyond English.
- Real-time (live-mic) analysis instead of only file upload.
- Integration with LLM-based feedback generation for more personalised,
  context-aware suggestions.
- Learner progress tracking dashboard across multiple sessions.
- Mobile-friendly / app version for on-the-go practice.
- Support for group/classroom evaluation and leaderboard features.

---

## 📚 References

- OpenAI Whisper: https://github.com/openai/whisper
- Sentence-BERT (Sentence-Transformers): https://www.sbert.net/
- Librosa Documentation: https://librosa.org/doc/latest/index.html
- Streamlit Documentation: https://docs.streamlit.io/
- Hugging Face Transformers: https://huggingface.co/docs/transformers/
- NLTK Documentation: https://www.nltk.org/
- fpdf2 Documentation: https://py-pdf.github.io/fpdf2/

---

## 👥 Team

Add your team member names and roles here.

| Member | Role |
|---|---|
| Member 1 | Pre-requisites, Project Flow, Structure Setup, Documentation |
| Member 2 | ... |
| Member 3 | ... |
