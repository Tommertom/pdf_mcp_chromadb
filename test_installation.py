#!/usr/bin/env python3
"""Simple test script to verify the MCP server can be initialized."""

import sys
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_imports():
    """Test that all modules can be imported."""
    try:
        from mcp_pdf_chroma import config
        from mcp_pdf_chroma.metadata_store import MetadataStore
        from mcp_pdf_chroma.pdf_processor import PDFProcessor
        from mcp_pdf_chroma.vector_db import ChromaDBManager
        from mcp_pdf_chroma.server import PDFChromaServer
        
        logger.info("✓ All imports successful")
        return True
    except Exception as e:
        logger.error(f"✗ Import failed: {e}")
        return False

def test_config():
    """Test configuration loading."""
    try:
        from mcp_pdf_chroma import config
        
        logger.info(f"✓ Config loaded:")
        logger.info(f"  - CHROMA_DB_PATH: {config.CHROMA_DB_PATH}")
        logger.info(f"  - PDF_CACHE_DIR: {config.PDF_CACHE_DIR}")
        logger.info(f"  - EMBEDDING_MODEL: {config.EMBEDDING_MODEL}")
        logger.info(f"  - CHUNK_SIZE: {config.CHUNK_SIZE}")
        logger.info(f"  - CHUNK_OVERLAP: {config.CHUNK_OVERLAP}")
        
        return True
    except Exception as e:
        logger.error(f"✗ Config test failed: {e}")
        return False

def test_metadata_store():
    """Test metadata store initialization."""
    try:
        from mcp_pdf_chroma.metadata_store import MetadataStore
        
        store = MetadataStore()
        logger.info("✓ MetadataStore initialized")
        return True
    except Exception as e:
        logger.error(f"✗ MetadataStore test failed: {e}")
        return False

def test_pdf_processor():
    """Test PDF processor initialization."""
    try:
        from mcp_pdf_chroma.pdf_processor import PDFProcessor
        
        processor = PDFProcessor()
        logger.info("✓ PDFProcessor initialized")
        return True
    except Exception as e:
        logger.error(f"✗ PDFProcessor test failed: {e}")
        return False

def main():
    """Run all tests."""
    logger.info("=" * 60)
    logger.info("MCP PDF ChromaDB Server - Installation Test")
    logger.info("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Metadata Store", test_metadata_store),
        ("PDF Processor", test_pdf_processor),
    ]
    
    results = []
    for name, test_func in tests:
        logger.info(f"\nTesting {name}...")
        results.append(test_func())
    
    logger.info("\n" + "=" * 60)
    logger.info(f"Results: {sum(results)}/{len(results)} tests passed")
    logger.info("=" * 60)
    
    if all(results):
        logger.info("✓ All tests passed! Server is ready to use.")
        logger.info("\nNote: ChromaDB and embeddings will be initialized on first use.")
        return 0
    else:
        logger.error("✗ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
