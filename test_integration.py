#!/usr/bin/env python3
"""Integration test for MCP PDF ChromaDB Server."""

import asyncio
import json
import sys
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def test_server():
    """Test the MCP server tools."""
    from mcp_pdf_chroma.server import PDFChromaServer
    
    logger.info("=" * 60)
    logger.info("MCP PDF ChromaDB Server - Integration Test")
    logger.info("=" * 60)
    
    # Initialize server
    logger.info("\n1. Initializing server...")
    server = PDFChromaServer()
    logger.info("✓ Server initialized successfully")
    
    # Test load_pdf
    logger.info("\n2. Testing load_pdf tool...")
    try:
        # Use a small public PDF for testing
        result = await server._load_pdf({
            "url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
            "filename": "test_document"
        })
        logger.info(f"✓ PDF loaded successfully:")
        logger.info(f"  - Filename: {result['filename']}")
        logger.info(f"  - Size: {result['filesize_mb']}")
        logger.info(f"  - Pages: {result['total_pages']}")
        logger.info(f"  - Chunks: {result['total_chunks']}")
    except Exception as e:
        logger.error(f"✗ load_pdf failed: {e}")
        return False
    
    # Test get_metadata
    logger.info("\n3. Testing get_metadata tool...")
    try:
        metadata = await server._get_metadata({"filename": "test_document"})
        logger.info(f"✓ Metadata retrieved:")
        logger.info(f"  - Filename: {metadata['filename']}")
        logger.info(f"  - Total pages: {metadata['total_pages']}")
        logger.info(f"  - Total chunks: {metadata['total_chunks']}")
    except Exception as e:
        logger.error(f"✗ get_metadata failed: {e}")
        return False
    
    # Test search_text
    logger.info("\n4. Testing search_text tool...")
    try:
        search_results = await server._search_text({
            "query": "dummy PDF",
            "top_k": 3,
            "filename": "test_document"
        })
        logger.info(f"✓ Search completed:")
        logger.info(f"  - Results found: {search_results['count']}")
        if search_results['results']:
            logger.info(f"  - Top result similarity: {search_results['results'][0]['similarity_score']}")
    except Exception as e:
        logger.error(f"✗ search_text failed: {e}")
        return False
    
    # Test give_page
    logger.info("\n5. Testing give_page tool...")
    try:
        page_result = await server._give_page({
            "filename": "test_document",
            "page_number": 1
        })
        logger.info(f"✓ Page retrieved:")
        logger.info(f"  - Page number: {page_result['page_number']}")
        logger.info(f"  - Text length: {len(page_result['text'])} characters")
        logger.info(f"  - Preview: {page_result['text'][:100]}...")
    except Exception as e:
        logger.error(f"✗ give_page failed: {e}")
        return False
    
    logger.info("\n" + "=" * 60)
    logger.info("✓ All integration tests passed!")
    logger.info("=" * 60)
    return True


async def main():
    """Main entry point."""
    try:
        success = await test_server()
        return 0 if success else 1
    except Exception as e:
        logger.error(f"Test failed with exception: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
