# EdCIL Tender Chatbot

## About the Project

Tender documents are often lengthy, and finding specific information in them can take quite a bit of time. I developed this chatbot to make that process simpler.

The EdCIL Tender Chatbot is a Python-based application that helps users find information from the EdCIL GPU and AI Services Tender PDF. Users can enter a question, and the chatbot searches the document to find the most relevant section and displays the retrieved information along with its source heading.

The idea behind this project was to make a large PDF document easier to search and understand through a simple interface.

## Technologies Used

- **Python** – Main programming language used for the application.
- **Streamlit** – Used to build the chatbot interface.
- **PyMuPDF** – Used to read and extract text from the PDF.
- **Sentence Transformers** – Used to understand the meaning of questions and document sections.
- **TF-IDF** – Used for keyword-based matching.
- **Scikit-learn** – Used for cosine similarity and comparing search results.
- **Regular Expressions** – Used to identify section headings and organize the document.

## How It Works

The chatbot works by following a few steps:

1. First, it reads the tender PDF and extracts its text using PyMuPDF.
2. The extracted text is organized into sections based on the headings in the document.
3. Sentence Transformers converts the sections and user's question into numerical representations called embeddings.
4. TF-IDF is used to compare keywords in the question with the document content.
5. Cosine similarity helps measure how closely the question matches each section.
6. Both semantic and keyword matching scores are combined to identify the most relevant section.
7. Finally, the chatbot displays the retrieved information along with its source heading.

The application focuses on retrieving information from the original tender rather than generating new answers. This helps keep the information connected to the reference document.

## Features

- Simple and user-friendly interface.
- Searches information directly from the tender PDF.
- Allows users to ask questions in natural language.
- Combines semantic search with keyword matching.
- Retrieves relevant sections from the document.
- Displays the source heading along with the retrieved information.
- Shows a message when relevant information is not found.

## Project Structure

```text
EdCIL-Tender-Chatbot/
│
├── app.py
├── tender.pdf
├── README.md
└── requirements.txt
```

## How to Run the Project

Follow these steps to run the chatbot on your computer.

**1. Install Python**

Make sure Python is installed on your system.

**2. Download the Project**

Download or clone this repository and open the project folder in VS Code or PowerShell.

**3. Create a Virtual Environment**

```bash
python -m venv venv
```

**4. Activate the Environment**

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install the Required Libraries**

```bash
pip install -r requirements.txt
```

**6. Start the Application**

```bash
python -m streamlit run app.py
```

Once the application starts, Streamlit will provide a local URL. Open it in your browser to use the chatbot.

*Note: An internet connection is required the first time the application runs to download the Sentence Transformer model.*

## Limitations

The chatbot is designed for searching and retrieving information from the provided tender document. It does not generate answers using a generative AI model.

The results depend on how relevant the retrieved section is to the user's question. If the chatbot cannot find sufficiently relevant information, it displays a message instead of making up an answer.

## Conclusion

Working on this project gave me practical experience with PDF text extraction, semantic search, keyword matching and similarity techniques.

It also helped me understand how these concepts can be combined to build a simple application that makes searching through lengthy documents easier.
