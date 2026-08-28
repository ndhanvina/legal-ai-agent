## Problem Statement

Legal teams — lawyers, paralegals, and in-house counsel — routinely work with large
archives of court judgments and case documents. These documents are long (often 50–100+
pages), written in dense legal language, and frequently exist only as scanned PDFs with
no searchable text.

When someone needs to answer a specific question — *"What compensation did the court
award in this case?"* or *"What did the court hold about the right to livelihood?"* — they
are stuck with two bad options:

1. **Read the entire document manually**, which is slow and doesn't scale past a handful
   of files.
2. **Keyword search (Ctrl+F)**, which fails whenever the question is phrased differently
   from the document — e.g. searching "compensation" misses a judgment that only uses
   "damages" or "quantum of relief," even though they mean the same thing.

This gets worse at scale. A firm or court records office may have hundreds or thousands
of judgments sitting in a shared drive, with no way to search them by *meaning*, filter
them by case metadata (court, date, parties, case type), or get a quick summary without
reading the whole thing.

**This project solves that** by turning a raw folder of legal documents into a searchable,
question-answerable knowledge base:

- Documents (including scanned PDFs) are OCR'd, split into meaningful chunks, and
  enriched with legal metadata (court name, case number, case type, decision date,
  petitioner, respondent, coram).
- Each chunk is embedded and stored in a vector database, enabling **semantic search** —
  finding relevant content by meaning, not exact wording.
- A LangGraph-orchestrated workflow detects what the user actually wants — a specific
  answer or a full-document summary — and routes the request accordingly, so summaries
  are built from the reconstructed full document rather than a handful of disconnected
  chunks.

In short: it replaces *"read the whole judgment or hope your keyword matches"* with
*"ask a question in plain English and get a grounded, cited answer from your own
document archive."*

## Architecture

## Installation instructions

## Tech Stack

- Python
- FastAPI
- Langchain
- LangGraph
- chromaDB
- GroqAPI

## API Examples

## Evaluation Approach

## Results

## Screenshots

## Limitations

## Future Improvements