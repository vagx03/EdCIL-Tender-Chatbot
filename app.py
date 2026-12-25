import streamlit as st
import fitz
import re
from pathlib import Path
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

st.title("EdCIL Tender Chatbot")
st.write("Ask questions about the EdCIL GPU and AI Services Tender.")

pdf_path = Path(__file__).parent / "tender.pdf"


@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


@st.cache_data
def load_pdf():
    doc = fitz.open(pdf_path)
    text = "\n".join(page.get_text() for page in doc)
    doc.close()

    sub_pattern = r"(?m)^\s*(\d+\.\d+)\s+([^\n]+)"
    sub_matches = [
        m for m in re.finditer(sub_pattern, text)
        if not re.search(r"\.{3,}", m.group(0))
    ]

    main_pattern = r"(?m)^\s*(\d+)\.\s+([^\n]+)"
    main_matches = [
        m for m in re.finditer(main_pattern, text)
        if not re.search(r"\.{3,}", m.group(0))
    ]

    all_headings = sorted(
        sub_matches + main_matches,
        key=lambda m: m.start()
    )

    sections = []

    for m in sub_matches:
        next_headings = [
            h.start() for h in all_headings
            if h.start() > m.start()
        ]

        end = min(next_headings) if next_headings else len(text)

        parent = m.group(1).split(".")[0]

        parent_titles = [
            h.group(2).strip()
            for h in main_matches
            if h.start() < m.start()
            and h.group(1) == parent
        ]

        parent_title = parent_titles[-1] if parent_titles else ""

        heading = (
            parent_title + " > " if parent_title else ""
        ) + m.group(1) + " " + m.group(2).strip()

        content = text[m.end():end].strip()
        content = re.sub(r"\s+", " ", content)

        if len(content) > 60:
            sections.append({
                "heading": heading,
                "text": content
            })

    return sections


if not pdf_path.exists():
    st.error("tender.pdf not found. Keep it in the same folder as app.py.")
    st.stop()


try:
    with st.spinner("Loading tender PDF and search model..."):
        sections = load_pdf()
        model = load_model()

        documents = [
            s["heading"] + " " + s["text"]
            for s in sections
        ]

        embeddings = model.encode(documents)

        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        tfidf = vectorizer.fit_transform(documents)

    st.success("PDF loaded successfully! You can now ask questions.")

except Exception as e:
    st.error(f"Unable to load the PDF: {e}")
    st.stop()


question = st.text_input("Enter your question:")

if st.button("Search") and question.strip():

    with st.spinner("Searching the tender..."):

        q_embedding = model.encode([question])

        semantic = cosine_similarity(
            q_embedding, embeddings
        )[0]

        keyword = cosine_similarity(
            vectorizer.transform([question]), tfidf
        )[0]

        scores = 0.65 * semantic + 0.35 * keyword

        words = set(re.findall(r"\w+", question.lower()))

        for i, section in enumerate(sections):
            heading_words = set(
                re.findall(r"\w+", section["heading"].lower())
            )

            matches = words & heading_words
            scores[i] += 0.12 * len(matches)

        best_index = scores.argmax()
        best_score = scores[best_index]

        if best_score >= 0.15:

            result = sections[best_index]

            st.subheader("Answer")

            with st.expander(
                "View complete retrieved section",
                expanded=True
            ):
                st.write(result["text"])

            st.caption(
                "Source: EdCIL Tender, " + result["heading"]
            )

        else:
            st.warning("No relevant information found in the tender.")
