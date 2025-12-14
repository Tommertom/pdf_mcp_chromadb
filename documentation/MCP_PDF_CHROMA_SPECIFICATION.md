# MCP PDF ChromaDB Server Specification

## Overview

A Python-based Model Context Protocol (MCP) server that provides PDF document processing, vectorization, and semantic search capabilities using ChromaDB with local embeddings.

## Architecture

### Core Components

1. **PDF Processing**: LangChain-based PDF loader and text chunker
2. **Vector Storage**: Persistent ChromaDB instance with local embeddings
3. **MCP Server**: Exposes tools via the Model Context Protocol
4. **Embedding Model**: Local embedding model (e.g., sentence-transformers)
5. **Metadata Storage**: In-memory storage for document metadata (dictionary/cache)
6. **Call Logging**: Automatic logging of all operations to `call_log.txt`

## Tools Specification

### 1. load_pdf

**Purpose**: Load a PDF from a URL, chunk it, and insert into ChromaDB with metadata.

**Parameters**:
- `url` (string, required): The URL of the PDF file to load
- `filename` (string, optional): Custom name for the document. If not provided, extract from URL

**Functionality**:
1. Download PDF from the provided URL
2. Extract text content from all pages using LangChain PDF loader
3. Split text into semantic chunks using LangChain text splitter
4. Generate embeddings for each chunk using local embedding model
5. Insert chunks into persistent ChromaDB collection with metadata:
   - `filename`: Name of the document
   - `page_number`: Original page number for each chunk
   - `chunk_index`: Sequential index of the chunk within the document
   - `source_url`: Original URL of the PDF
6. Store document metadata in server memory for quick retrieval

**Returns**:
- Object containing document metadata:
  - `filename`: Name of the document
  - `source_url`: Original URL of the PDF
  - `filesize`: Size of the PDF file in bytes
  - `filesize_mb`: Size in megabytes (formatted)
  - `total_pages`: Number of pages in the PDF
  - `total_chunks`: Number of chunks created and inserted
  - `created_at`: ISO timestamp of when document was loaded
  - `status`: "success" or "error"
  - `message`: Success or error message

**Example Request**:
```json
{
  "url": "https://example.com/document.pdf",
  "filename": "research_paper_2024"
}
```

**Example Response**:
```json
{
  "filename": "research_paper_2024",
  "source_url": "https://example.com/document.pdf",
  "filesize": 2458624,
  "filesize_mb": "2.34 MB",
  "total_pages": 42,
  "total_chunks": 156,
  "created_at": "2025-12-14T17:57:44.132Z",
  "status": "success",
  "message": "Successfully loaded 'research_paper_2024' with 156 chunks from 42 pages"
}
```

---

### 2. search_text

**Purpose**: Perform semantic search on the vector database and return relevant text fragments.

**Parameters**:
- `query` (string, required): The search prompt/question
- `top_k` (integer, required): Number of results to return (default: 5)
- `filename` (string, optional): Filter results by specific document filename

**Functionality**:
1. Generate embedding for the query using the same local model
2. Perform similarity search in ChromaDB
3. Apply metadata filter if filename is provided
4. Return top-k most relevant chunks with metadata

**Returns**:
- Array of result objects, each containing:
  - `text`: The text fragment/chunk
  - `filename`: Source document name
  - `page_number`: Page number in original PDF
  - `chunk_index`: Position of chunk in document
  - `similarity_score`: Relevance score (0-1)
  - `source_url`: Original PDF URL

**Example**:
```json
{
  "query": "What are the key findings about climate change?",
  "top_k": 10,
  "filename": "climate_report_2024"
}
```

---

### 3. get_metadata

**Purpose**: Retrieve stored metadata for a loaded document.

**Parameters**:
- `filename` (string, required): Name of the document

**Functionality**:
1. Look up document metadata from in-memory storage
2. Return comprehensive document information

**Returns**:
- Object containing document metadata:
  - `filename`: Name of the document
  - `source_url`: Original URL of the PDF
  - `filesize`: Size of the PDF file in bytes
  - `filesize_mb`: Size in megabytes (formatted)
  - `total_pages`: Number of pages in the PDF
  - `total_chunks`: Number of chunks stored in database
  - `created_at`: ISO timestamp of when document was loaded
  - `last_accessed`: ISO timestamp of last search or page retrieval
  - `chunk_size`: Configuration used for chunking
  - `chunk_overlap`: Overlap configuration used

**Error Handling**:
- Document not found in metadata storage

**Example Request**:
```json
{
  "filename": "research_paper_2024"
}
```

**Example Response**:
```json
{
  "filename": "research_paper_2024",
  "source_url": "https://example.com/document.pdf",
  "filesize": 2458624,
  "filesize_mb": "2.34 MB",
  "total_pages": 42,
  "total_chunks": 156,
  "created_at": "2025-12-14T17:57:44.132Z",
  "last_accessed": "2025-12-14T18:15:22.456Z",
  "chunk_size": 1000,
  "chunk_overlap": 200
}
```

---

### 4. give_page

**Purpose**: Extract and return the full text content of a specific page from a loaded PDF.

**Parameters**:
- `filename` (string, required): Name of the document
- `page_number` (integer, required): Page number to extract (1-indexed)

**Functionality**:
1. Verify the document exists in the database
2. Retrieve the original PDF (cached locally or re-download from stored URL)
3. Extract text from the specified page number
4. Return plain text content

**Returns**:
- Object containing:
  - `filename`: Document name
  - `page_number`: Requested page number
  - `text`: Full plain text content of the page
  - `total_pages`: Total number of pages in the document

**Error Handling**:
- Document not found
- Invalid page number (out of range)
- PDF access/parsing errors

**Example**:
```json
{
  "filename": "research_paper_2024",
  "page_number": 5
}
```

---

## Technical Implementation Details

### Dependencies

```python
# Core MCP
mcp

# PDF Processing
langchain
langchain-community
pypdf or pymupdf

# Vector Database
chromadb

# Embeddings
sentence-transformers  # For local embeddings
torch  # Required for sentence-transformers

# Utilities
requests  # For downloading PDFs
pathlib  # For file management
```

### ChromaDB Configuration

**Collection Name**: `pdf_documents`

**Persistence**:
- Storage path: `./chroma_db` (configurable via environment variable)
- Persistent client initialization

**Embedding Function**:
- Model: `all-MiniLM-L6-v2` (or configurable)
- Dimension: 384 (model-dependent)
- Local execution (no API calls)

**Metadata Schema** (per chunk in ChromaDB):
```python
{
  "filename": str,
  "page_number": int,
  "chunk_index": int,
  "source_url": str,
  "total_pages": int,
  "created_at": str  # ISO timestamp
}
```

### In-Memory Metadata Storage

**Purpose**: Fast access to document-level metadata without querying ChromaDB

**Structure**:
```python
# Dictionary keyed by filename
metadata_store = {
  "filename": {
    "filename": str,
    "source_url": str,
    "filesize": int,  # bytes
    "filesize_mb": str,  # formatted string
    "total_pages": int,
    "total_chunks": int,
    "created_at": str,  # ISO timestamp
    "last_accessed": str,  # ISO timestamp
    "chunk_size": int,
    "chunk_overlap": int,
    "pdf_cache_path": str  # local cached file path
  }
}
```

**Persistence**:
- Stored in memory during server runtime
- Optionally persisted to JSON file for recovery after restart
- Automatically updated on document load and access

### LangChain Text Processing

**PDF Loader**:
- `PyPDFLoader` or `UnstructuredPDFLoader`
- Extract text while preserving page numbers

**Text Splitter**:
- `RecursiveCharacterTextSplitter`
- Configuration:
  - `chunk_size`: 1000 characters (configurable)
  - `chunk_overlap`: 200 characters (configurable)
  - `separators`: ["\n\n", "\n", " ", ""]

### Error Handling

The server should handle:
1. **Network errors**: Failed PDF downloads
2. **PDF parsing errors**: Corrupted or encrypted PDFs
3. **Storage errors**: ChromaDB persistence issues
4. **Memory errors**: Large PDF handling
5. **Invalid inputs**: Malformed URLs, invalid page numbers

### Configuration

Environment variables:
```bash
CHROMA_DB_PATH=./chroma_db
EMBEDDING_MODEL=all-MiniLM-L6-v2
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_PDF_SIZE_MB=50
PDF_CACHE_DIR=./pdf_cache
METADATA_PERSISTENCE_FILE=./metadata_store.json
```

## Usage Flow

### Example Workflow

1. **Load a PDF**:
   ```
   load_pdf(url="https://arxiv.org/pdf/2301.12345.pdf", filename="transformer_paper")
   → Returns: {
       "filename": "transformer_paper",
       "filesize": 3145728,
       "filesize_mb": "3.00 MB",
       "total_pages": 68,
       "total_chunks": 245,
       "status": "success",
       "message": "Successfully loaded 'transformer_paper' with 245 chunks from 68 pages"
     }
   ```

2. **Get document metadata**:
   ```
   get_metadata(filename="transformer_paper")
   → Returns: Complete metadata including filesize, pages, chunks, timestamps
   ```

3. **Search for content**:
   ```
   search_text(query="attention mechanism", top_k=5, filename="transformer_paper")
   → Returns: 5 most relevant chunks about attention mechanisms
   ```

4. **Get full page**:
   ```
   give_page(filename="transformer_paper", page_number=3)
   → Returns: Full text of page 3
   ```

## Performance Considerations

1. **Initial Load**: First PDF load includes model download/initialization
2. **Embedding Speed**: ~100-500 chunks/second (hardware dependent)
3. **Search Speed**: Sub-second for collections up to 100K chunks
4. **Storage**: ~1KB per chunk (text + embedding + metadata)

## Security Considerations

1. **URL Validation**: Verify URLs before downloading
2. **File Size Limits**: Enforce maximum PDF size
3. **Sandboxing**: Isolate PDF processing
4. **Input Sanitization**: Validate all user inputs
5. **Rate Limiting**: Prevent abuse of download functionality

## Call Logging

The server automatically logs all operations to `call_log.txt` for auditing and monitoring purposes.

### Logged Operations

1. **PDF Loading (LOAD_PDF)**
   - Timestamp (UTC)
   - URL and filename
   - Complete metadata (filesize, pages, chunks, status)
   - Example:
     ```json
     [2025-12-14T18:17:43.181758Z] LOAD_PDF
     {
       "url": "https://example.com/doc.pdf",
       "filename": "my_document",
       "metadata": {
         "filesize": 2458624,
         "filesize_mb": "2.34 MB",
         "total_pages": 42,
         "total_chunks": 156,
         "created_at": "2025-12-14T18:17:43.181235Z",
         "status": "success"
       }
     }
     ```

2. **Search Queries (SEARCH_TEXT)**
   - Timestamp (UTC)
   - Query text
   - Top-k parameter
   - Filename filter (if provided)
   - Number of results returned
   - Example:
     ```json
     [2025-12-14T18:17:43.239996Z] SEARCH_TEXT
     {
       "query": "attention mechanism",
       "top_k": 5,
       "filename_filter": "transformer_paper",
       "results_count": 5
     }
     ```

### Log File Format

- **Location**: `./call_log.txt` (working directory)
- **Format**: Timestamped JSON entries
- **Encoding**: UTF-8
- **Rotation**: Manual (no automatic rotation)

### Use Cases

- **Auditing**: Track which PDFs were processed and when
- **Analytics**: Understand query patterns and user behavior
- **Debugging**: Investigate issues with specific operations
- **Compliance**: Maintain records of document access

## Future Enhancements

1. Support for additional document formats (DOCX, TXT, HTML)
2. Batch processing of multiple PDFs
3. Document deletion/update capabilities
4. Advanced filtering (date range, document type)
5. Hybrid search (keyword + semantic)
6. Multi-language support
7. Custom chunking strategies
8. OCR for scanned PDFs
9. List all loaded documents (return all metadata)
10. Document statistics and analytics

## MCP Server Implementation

The server will implement the MCP protocol specification:
- Tool discovery and listing
- JSON-RPC 2.0 message handling
- Proper error responses
- Server capabilities advertisement

### Server Metadata

```json
{
  "name": "pdf-chroma-server",
  "version": "1.0.0",
  "description": "MCP server for PDF processing and semantic search with ChromaDB",
  "capabilities": {
    "tools": true
  }
}
```

## Testing Requirements

1. **Unit Tests**: Individual tool functionality
2. **Integration Tests**: End-to-end workflows
3. **Performance Tests**: Large PDF handling
4. **Error Tests**: Edge cases and error conditions

## Documentation

Provide:
1. Installation guide
2. Configuration reference
3. API documentation
4. Example usage scripts
5. Troubleshooting guide
