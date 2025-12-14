# Call Logging - Example and Reference

The MCP PDF ChromaDB Server automatically logs all operations to `call_log.txt` in the working directory.

## Log File Structure

The log file contains timestamped JSON entries for all major operations:

```
=== MCP PDF ChromaDB Server - Call Log ===
Started: 2025-12-14T18:17:42.742947Z
============================================================

[2025-12-14T18:17:43.181758Z] LOAD_PDF
{
  "url": "https://example.com/document.pdf",
  "filename": "my_document",
  "metadata": { ... }
}
------------------------------------------------------------

[2025-12-14T18:17:43.239996Z] SEARCH_TEXT
{
  "query": "search query",
  "top_k": 5,
  ...
}
------------------------------------------------------------
```

## Logged Operations

### 1. PDF Loading (LOAD_PDF)

Every time a PDF is loaded using `load_pdf`, a complete entry is logged with:
- URL of the source PDF
- Filename assigned to the document
- Complete metadata including:
  - File size (bytes and MB)
  - Total pages
  - Total chunks created
  - Creation timestamp
  - Status (success/error)

**Example Entry:**
```json
[2025-12-14T18:17:43.181758Z] LOAD_PDF
{
  "url": "https://arxiv.org/pdf/1706.03762.pdf",
  "filename": "attention_is_all_you_need",
  "metadata": {
    "filename": "attention_is_all_you_need",
    "source_url": "https://arxiv.org/pdf/1706.03762.pdf",
    "filesize": 2215244,
    "filesize_mb": "2.11 MB",
    "total_pages": 15,
    "total_chunks": 78,
    "created_at": "2025-12-14T18:17:43.181235Z",
    "status": "success",
    "message": "Successfully loaded 'attention_is_all_you_need' with 78 chunks from 15 pages"
  }
}
```

### 2. Search Queries (SEARCH_TEXT)

Every search query made by agents is logged with:
- The exact query text
- Top-k parameter (number of results requested)
- Filename filter (if specified)
- Number of results actually returned

**Example Entry:**
```json
[2025-12-14T18:17:43.239996Z] SEARCH_TEXT
{
  "query": "How does multi-head attention work in transformers?",
  "top_k": 5,
  "filename_filter": "attention_is_all_you_need",
  "results_count": 5
}
```

**Example without filename filter:**
```json
[2025-12-14T18:18:12.456789Z] SEARCH_TEXT
{
  "query": "What are the main findings?",
  "top_k": 10,
  "filename_filter": null,
  "results_count": 8
}
```

## Use Cases

### 1. Auditing Document Access

Track which documents were loaded and when:

```bash
# Extract all PDF loading events
grep "LOAD_PDF" call_log.txt

# Find when a specific document was loaded
grep -A 10 "my_document" call_log.txt
```

### 2. Analyzing Search Patterns

Understand what users are searching for:

```bash
# Extract all search queries
grep "SEARCH_TEXT" call_log.txt

# Find searches for specific topics
grep -A 5 "attention mechanism" call_log.txt
```

### 3. Monitoring Usage

```bash
# Watch log in real-time
tail -f call_log.txt

# Count operations
echo "PDF loads: $(grep -c 'LOAD_PDF' call_log.txt)"
echo "Searches: $(grep -c 'SEARCH_TEXT' call_log.txt)"
```

### 4. Debugging Issues

```bash
# Find recent activity
tail -n 100 call_log.txt

# Search for errors
grep "error" call_log.txt

# Find operations for specific document
grep -B 2 -A 10 "specific_filename" call_log.txt
```

## Real-World Examples

### Example 1: Research Paper Analysis Session

```
[2025-12-14T09:15:23.123456Z] LOAD_PDF
{
  "url": "https://arxiv.org/pdf/1706.03762.pdf",
  "filename": "transformer_paper",
  "metadata": {
    "total_pages": 15,
    "total_chunks": 78,
    "status": "success"
  }
}
------------------------------------------------------------

[2025-12-14T09:16:45.234567Z] SEARCH_TEXT
{
  "query": "What is the architecture of the transformer model?",
  "top_k": 5,
  "filename_filter": "transformer_paper",
  "results_count": 5
}
------------------------------------------------------------

[2025-12-14T09:18:12.345678Z] SEARCH_TEXT
{
  "query": "How does positional encoding work?",
  "top_k": 3,
  "filename_filter": "transformer_paper",
  "results_count": 3
}
------------------------------------------------------------

[2025-12-14T09:20:34.456789Z] SEARCH_TEXT
{
  "query": "What are the training hyperparameters?",
  "top_k": 5,
  "filename_filter": "transformer_paper",
  "results_count": 4
}
```

### Example 2: Multi-Document Research

```
[2025-12-14T10:00:00.000000Z] LOAD_PDF
{
  "filename": "bert_paper",
  "metadata": { "total_pages": 16, "total_chunks": 85 }
}
------------------------------------------------------------

[2025-12-14T10:05:00.000000Z] LOAD_PDF
{
  "filename": "gpt3_paper",
  "metadata": { "total_pages": 75, "total_chunks": 312 }
}
------------------------------------------------------------

[2025-12-14T10:10:00.000000Z] SEARCH_TEXT
{
  "query": "What is transfer learning in NLP?",
  "top_k": 10,
  "filename_filter": null,
  "results_count": 10
}
```
This search queries across all loaded documents!

## Log Analysis Scripts

### Count operations by type

```bash
#!/bin/bash
echo "=== Call Log Statistics ==="
echo "Total PDF loads: $(grep -c 'LOAD_PDF' call_log.txt)"
echo "Total searches: $(grep -c 'SEARCH_TEXT' call_log.txt)"
echo ""
echo "Recent 5 operations:"
tail -n 50 call_log.txt | grep -E '\[.*\] (LOAD_PDF|SEARCH_TEXT)'
```

### Extract all queries to a file

```bash
#!/bin/bash
grep -A 5 'SEARCH_TEXT' call_log.txt | grep '"query"' > all_queries.txt
echo "Extracted $(wc -l < all_queries.txt) queries to all_queries.txt"
```

### Find documents loaded today

```bash
#!/bin/bash
TODAY=$(date -u +%Y-%m-%d)
grep -A 10 "LOAD_PDF" call_log.txt | grep -B 1 "$TODAY" | grep '"filename"'
```

## Log Management

### Viewing

```bash
# View entire log
cat call_log.txt

# View last 50 lines
tail -n 50 call_log.txt

# Watch in real-time
tail -f call_log.txt

# Search for specific content
grep "transformer" call_log.txt
```

### Backup

```bash
# Backup before clearing
cp call_log.txt call_log_backup_$(date +%Y%m%d).txt

# Archive old logs
gzip call_log_backup_*.txt
```

### Rotation

The log file grows indefinitely. To rotate:

```bash
# Manual rotation
mv call_log.txt call_log_$(date +%Y%m%d_%H%M%S).txt
# Server will create new call_log.txt on next operation
```

### Clearing

```bash
# Clear log (server will recreate with header)
rm call_log.txt
# Or truncate
> call_log.txt
```

## Privacy Considerations

The call log contains:
- ✅ **Logged**: URLs, filenames, queries, timestamps
- ❌ **Not logged**: Actual document content, search results content

**Important Notes:**
- Queries may contain sensitive information
- URLs may reveal document sources
- Protect `call_log.txt` with appropriate file permissions:
  ```bash
  chmod 600 call_log.txt  # Owner read/write only
  ```

## Integration with Monitoring Tools

### Parsing for Analytics

Python example:
```python
import json
import re
from datetime import datetime

def parse_log(filename='call_log.txt'):
    operations = []
    with open(filename, 'r') as f:
        content = f.read()
        
    # Extract operations
    pattern = r'\[(.*?)\] (\w+)\n({.*?})\n-+'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for timestamp, op_type, data in matches:
        operations.append({
            'timestamp': timestamp,
            'type': op_type,
            'data': json.loads(data)
        })
    
    return operations

# Usage
ops = parse_log()
print(f"Total operations: {len(ops)}")
print(f"PDFs loaded: {sum(1 for op in ops if op['type'] == 'LOAD_PDF')}")
print(f"Searches: {sum(1 for op in ops if op['type'] == 'SEARCH_TEXT')}")
```

### Feeding to Log Management Systems

The structured JSON format makes it easy to ingest into:
- **ELK Stack** (Elasticsearch, Logstash, Kibana)
- **Splunk**
- **CloudWatch** (AWS)
- **Application Insights** (Azure)
- **Cloud Logging** (Google Cloud)

Example Logstash config:
```ruby
input {
  file {
    path => "/path/to/call_log.txt"
    start_position => "beginning"
    codec => multiline {
      pattern => "^\["
      negate => true
      what => "previous"
    }
  }
}

filter {
  json {
    source => "message"
  }
}

output {
  elasticsearch {
    hosts => ["localhost:9200"]
    index => "mcp-pdf-logs-%{+YYYY.MM.dd}"
  }
}
```

## Summary

The call logging feature provides:
- ✅ **Complete audit trail** of all operations
- ✅ **Query analytics** for understanding usage patterns
- ✅ **Debugging support** with timestamped entries
- ✅ **Compliance records** for document access
- ✅ **Structured JSON format** for easy parsing
- ✅ **Automatic logging** with no configuration needed

The log file is created automatically in the working directory and requires no setup!
