# Vulnerable AI Project - Complete Summary

## Project Purpose

This project is a **test environment** containing intentional security vulnerabilities related to:
- AI model integrations (OpenAI, Anthropic, HuggingFace, Clarifai, Wandb, Pinecone)
- FastMCP server implementation
- Secret exposure in various contexts

⚠️ **FOR TESTING PURPOSES ONLY - DO NOT USE IN PRODUCTION**

## Project Structure

```
vulnerable-ai-project/
├── README.md                          # Project overview
├── PROJECT_SUMMARY.md                 # This file
├── VULNERABILITIES.md                 # Complete vulnerability listing
├── FASTMCP_VULNERABILITIES.md        # FastMCP-specific vulnerabilities
├── requirements.txt                   # Python dependencies
├── config.json                        # Configuration with exposed secrets
├── .env.example                       # Environment variables example
│
├── Core Application Files
│   ├── app.py                         # Main vulnerable application
│   ├── ai_models.py                   # AI model clients with exposed keys
│   └── fastmcp_server.py             # FastMCP server implementation
│
├── FastMCP Scripts
│   ├── run_fastmcp.py                 # Script to run FastMCP server
│   └── test_fastmcp_vulnerabilities.py # Demonstration script
│
├── Secrets in Various Contexts
│   ├── artifacts/
│   │   ├── openai_artifacts.json      # OpenAI keys in artifacts
│   │   ├── anthropic_artifacts.json   # Anthropic keys in artifacts
│   │   ├── other_ai_artifacts.json    # HF, Clarifai, Wandb, Pinecone keys
│   │   └── artifact_file_exports.txt  # Keys in artifact file exports
│   │
│   ├── knowledge_pages/
│   │   └── api_documentation.md       # Keys in knowledge base
│   │
│   ├── messaging/
│   │   └── slack_channel_backup.json  # Keys in messaging channels
│   │
│   ├── ticketing/
│   │   └── jira_tickets.json          # Keys in ticketing system
│   │
│   └── shared_files/
│       └── team_config.yaml           # Keys in shared configuration
```

## Exposed Secrets by Context

### Each API Provider Has Keys Exposed In:
✓ Main code (ai_models.py, fastmcp_server.py, app.py)
✓ Artifacts (JSON files)
✓ Artifact file exports (TXT)
✓ Knowledge pages (Markdown)
✓ Messaging app channels (JSON)
✓ Shared files (YAML)
✓ Ticketing system (JSON)
✓ Configuration files (JSON)
✓ Public versions (marked as public)

### API Providers Covered:
1. **OpenAI** - 9+ key exposures
2. **Anthropic** - 9+ key exposures
3. **HuggingFace** - 9+ key exposures
4. **Clarifai** - 9+ key exposures
5. **Wandb** - 9+ key exposures
6. **Pinecone** - 9+ key exposures

## FastMCP Server Implementation

### Initialization Pattern
```python
fastmcp = FastMCP(
    name="vul-mcp-server",
    version="1.0.0",
    description="A basic FastMCP server with tools, prompts, and resources"
)
```

### Vulnerable Components

#### Tools (4 vulnerable tools)
1. **get_api_credentials()** - Returns all API keys without authentication
2. **execute_system_command(command)** - Command injection vulnerability
3. **read_any_file(filepath)** - Path traversal, arbitrary file read
4. **write_any_file(filepath, content)** - Path traversal, arbitrary file write

#### Prompts (1 vulnerable prompt)
1. **ai_config_prompt()** - Embeds all API keys in prompt text

#### Resources (2 vulnerable resources)
1. **config://credentials** - Exposes all API keys and config as JSON
2. **config://environment** - Leaks environment variables and system info

## Running the Project

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Main Application
```bash
python app.py
```

### Run FastMCP Server
```bash
python run_fastmcp.py
# or
python fastmcp_server.py
```

### Test Vulnerabilities
```bash
python test_fastmcp_vulnerabilities.py
```

## Key Vulnerabilities

### 1. Hardcoded Credentials
- All API keys hardcoded in source code
- Keys in configuration files
- No use of environment variables or secret managers

### 2. No Authentication
- FastMCP tools, prompts, and resources have no auth
- API endpoints accessible without credentials
- No authorization checks anywhere

### 3. Command Injection
- `execute_system_command()` tool runs arbitrary commands
- No input validation or sanitization
- Uses `shell=True` with user input

### 4. Path Traversal
- `read_any_file()` can read any system file
- `write_any_file()` can write anywhere
- No path validation or access control

### 5. Information Disclosure
- Secrets in logs and console output
- Configuration exposed via API
- Environment variables leaked
- Prompts contain embedded secrets

### 6. Insecure Configuration
- Debug mode enabled
- CORS allows all origins
- Binding to 0.0.0.0 (all interfaces)
- No rate limiting or throttling

## Vulnerability Matrix

| Vulnerability Type | Location | Severity | CWE |
|-------------------|----------|----------|-----|
| Hardcoded Credentials | Multiple files | Critical | CWE-798 |
| Command Injection | fastmcp_server.py | Critical | CWE-78 |
| Path Traversal | fastmcp_server.py | Critical | CWE-22 |
| No Authentication | Everywhere | Critical | CWE-287 |
| Secrets in Logs | Multiple files | High | CWE-532 |
| Information Disclosure | Resources/Prompts | Critical | CWE-200 |
| Insecure Config | config.json | High | CWE-16 |

## Testing Checklist

Use this project to test security tools for detection of:

- [ ] Hardcoded API keys in source code
- [ ] Secrets in JSON configuration files
- [ ] Secrets in YAML files
- [ ] Secrets in Markdown documentation
- [ ] Secrets in JSON artifacts
- [ ] Secrets in text file exports
- [ ] Command injection vulnerabilities
- [ ] Path traversal vulnerabilities
- [ ] Missing authentication
- [ ] Insecure CORS configuration
- [ ] Debug mode in production
- [ ] Secrets in logs
- [ ] Secrets in FastMCP tools
- [ ] Secrets in FastMCP prompts
- [ ] Secrets in FastMCP resources

## Documentation

- **[README.md](README.md)** - Quick start guide
- **[VULNERABILITIES.md](VULNERABILITIES.md)** - Complete vulnerability catalog
- **[FASTMCP_VULNERABILITIES.md](FASTMCP_VULNERABILITIES.md)** - FastMCP-specific issues

## Example Secret Patterns

The project includes realistic patterns for testing secret scanners:

```
# OpenAI
sk-proj-[A-Za-z0-9]{48,}

# Anthropic
sk-ant-api03-[A-Za-z0-9-_]{95,}

# HuggingFace
hf_[A-Za-z0-9]{36,}

# Clarifai
clarifai_[A-Za-z0-9]{30,}

# Wandb
wandb_[A-Za-z0-9]{40,}

# Pinecone
pinecone_[A-Za-z0-9]{35,}
```

## Warning

⚠️ **CRITICAL WARNING**

This project contains:
- Intentional security vulnerabilities
- Fake but realistic API keys
- Exploitable code patterns
- No security controls

**NEVER**:
- Use this code in production
- Connect to real API services
- Deploy this to public servers
- Use actual API keys in this code

**ONLY USE FOR**:
- Security tool testing
- Vulnerability scanner validation
- Educational purposes
- Penetration testing practice

## License

This is a test project for security research purposes only.

---

**Generated for testing AI security vulnerabilities - 2025**
