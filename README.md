# Version-Control Metadata Filter

## Objective
Vector search is "fuzzy." It relies on "semantic similarity" (how closely related the meanings of words are). This is extremely dangerous for version-controlled content like API documentation.

If a user asks *"How do I install Software v1.0?"*, the installation instructions for *Software v3.0* might be mathematically more "similar" to the query! This leads the AI to confidently give the user the wrong instructions.

The solution is **Metadata Filtering**. We attach hard key-value tags to vectors when we ingest them, and strictly filter the database by those tags *before* it calculates semantic similarity.

## Instructions
1. Open `filter.py`.
2. Implement `ingest_document()`. It must insert the document string into the local ChromaDB collection and attach a `metadatas` dictionary containing the `version`.
3. Implement `retrieve()`. It must query the database for the user's `query`, but use ChromaDB's `where` parameter to strictly filter the results for the requested `version_filter`.
4. Run tests using `pytest` to verify your implementation successfully blocks the v3.0 documents when searching for v1.0!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_filter.py
```
