# EdCIL Tender Chatbot (simple extractive version)

## What it does
- Reads `tender.pdf`.
- Searches the PDF using TF-IDF text matching.
- Shows the most relevant text directly from the tender with page numbers.
- Does not use an AI API or generate/paraphrase answers. If it cannot find a match, it says so.

## Files
- `app.py` - chatbot application
- `tender.pdf` - reference tender PDF
- `requirements.txt` - required Python packages

## Run on Windows (PowerShell)

1. Install Python.
2. Open PowerShell in this folder.
3. Create a virtual environment:

   `python -m venv venv`

4. Activate it:

   `.\venv\Scripts\Activate.ps1`

5. Install packages:

   `pip install -r requirements.txt`

6. Start the chatbot:

   `streamlit run app.py`

The app opens in your browser. Type a question in the chat box.

## How it works (for project demonstration)
1. PyMuPDF reads text from each page of the PDF.
2. The text is split into paragraphs and each paragraph keeps its page number.
3. TF-IDF converts the paragraphs and the user's question into numerical vectors.
4. Cosine similarity finds the paragraphs most related to the question.
5. The app displays the original tender text and page number. No generative AI model is used.

## Important limitation
This is a basic keyword/text-similarity search chatbot. It works best when the question uses words that also appear in the tender. It may not understand every synonym or complex question. It deliberately does not invent an answer.
