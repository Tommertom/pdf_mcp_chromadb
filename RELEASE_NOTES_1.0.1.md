# Release Notes - Version 1.0.1

**Released:** December 14, 2024

## Overview

Documentation update release focusing on simplified installation and usage with `uvx` (Python's `npx` equivalent).

## Changes

### Documentation Updates

#### README.md - Simplified Installation
- **Updated to use `uvx` as the primary installation method**
- Removed multiple installation options to reduce confusion
- Single streamlined path: `uvx mcp-pdf-chroma`
- Clearer Quick Start section
- All configuration examples now use `uvx`

#### New Documentation Files
- **NPX_VS_UVX.md** - Comprehensive comparison of npx vs uvx for users coming from Node.js
- **VSCODE_SETUP.md** - Complete VSCode setup guide with uvx

### Key Improvements

1. **Simpler Onboarding**
   - One command to run: `uvx mcp-pdf-chroma`
   - No need to install the package first
   - Works like `npx` for Node.js developers

2. **Updated Examples**
   - VSCode configuration uses uvx
   - Claude Desktop configuration uses uvx
   - Environment variables configuration included

3. **Better Documentation Structure**
   - Quick Start section leads with uvx
   - Installation section simplified
   - Links to detailed guides for advanced usage

## Installation

### Using uvx (Recommended)

```bash
uvx mcp-pdf-chroma
```

> **Note:** Requires `uv` to be installed: `pip install uv`

## Configuration

### VSCode
```json
{
  "mcp.servers": {
    "pdf-chroma": {
      "command": "uvx",
      "args": ["mcp-pdf-chroma"]
    }
  }
}
```

### Claude Desktop
```json
{
  "mcpServers": {
    "pdf-chroma": {
      "command": "uvx",
      "args": ["mcp-pdf-chroma"]
    }
  }
}
```

## Upgrade Instructions

If you previously installed with pip:

```bash
# No action needed - uvx will download the latest version automatically
uvx mcp-pdf-chroma
```

## What's Next

Future releases may include:
- Additional PDF processing features
- Performance improvements
- Enhanced search capabilities

## Links

- **PyPI Package**: https://pypi.org/project/mcp-pdf-chroma/1.0.1/
- **GitHub Repository**: https://github.com/yourusername/mcp_pdf_chroma
- **Documentation**: https://github.com/yourusername/mcp_pdf_chroma#readme

## Support

- Report issues: https://github.com/yourusername/mcp_pdf_chroma/issues
- Questions: See documentation or open an issue

---

**Full Changelog**: https://github.com/yourusername/mcp_pdf_chroma/compare/v1.0.0...v1.0.1
