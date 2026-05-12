# pyrefly: ignore [missing-import]
import chromadb

class MetadataRAG:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection(name="versioned_docs")

    def ingest_document(self, text: str, version: str, doc_id: str):
        """
        Ingest a document into the ChromaDB collection.
        You MUST attach a metadata dictionary containing the 'version' key.
        """
        # TODO: Implement document ingestion with metadata
        pass

    def retrieve(self, query: str, version_filter: str) -> list[str]:
        """
        Query the collection for the closest match to the `query`.
        You MUST filter the results so that it only returns documents
        where the metadata 'version' exactly matches `version_filter`.
        
        Return the list of retrieved document strings.
        """
        # TODO: Implement metadata-filtered retrieval
        pass
