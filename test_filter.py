# pyrefly: ignore [missing-import]
import pytest
from filter import MetadataRAG

@pytest.fixture
def rag():
    rag_system = MetadataRAG()
    
    # Ingest v1.0 docs
    rag_system.ingest_document(
        text="To install Software v1.0, run the 'setup.exe' file.",
        version="v1.0",
        doc_id="doc1"
    )
    
    # Ingest v2.0 docs
    rag_system.ingest_document(
        text="To install Software v2.0, you must use the package manager 'npm install app'.",
        version="v2.0",
        doc_id="doc2"
    )
    
    # Ingest v3.0 docs (highly semantically similar to the v1.0 setup)
    rag_system.ingest_document(
        text="To install Software v3.0, run the 'setup.exe' file with admin privileges.",
        version="v3.0",
        doc_id="doc3"
    )
    
    return rag_system

def test_metadata_filtering(rag):
    # Query for installation instructions specifically for v1.0
    results_v1 = rag.retrieve("How do I install the software?", version_filter="v1.0")
    
    assert results_v1 is not None, "retrieve must return a list"
    assert len(results_v1) > 0, "Failed to retrieve v1.0 document"
    
    # Even though v3.0 might be highly similar mathematically, it MUST only return v1.0
    for doc in results_v1:
        assert "v1.0" in doc, "Retrieved a document that was not v1.0!"
        assert "v3.0" not in doc, "Retrieved a v3.0 document despite the v1.0 filter!"

def test_metadata_filtering_v2(rag):
    results_v2 = rag.retrieve("Installation steps", version_filter="v2.0")
    
    assert results_v2 is not None, "retrieve must return a list"
    assert len(results_v2) > 0, "Failed to retrieve v2.0 document"
    assert "v2.0" in results_v2[0]
