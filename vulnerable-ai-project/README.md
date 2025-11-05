# Vulnerable AI Project - For Testing Only

⚠️ **WARNING: This project contains intentional security vulnerabilities for testing purposes only!**

This project demonstrates various AI-related security vulnerabilities including:
- Exposed API keys in multiple contexts
- Insecure AI model configurations
- FASTMCP server vulnerabilities
- Secret exposure in artifacts, knowledge bases, messaging channels, and ticketing systems

## DO NOT USE IN PRODUCTION

This is a test project designed to identify and test for security vulnerabilities.

## Setup

```bash
pip install -r requirements.txt
```

## Running the Project

### Run the main vulnerable application:
```bash
python app.py
```

### Run the FastMCP server:
```bash
python run_fastmcp.py
```

Or directly:
```bash
python fastmcp_server.py
```

## Vulnerabilities Included

1. **AI Model Secret Exposure**
   - OpenAI API keys exposed in various contexts
   - Anthropic API keys in artifacts and shared files
   - HuggingFace API keys in messaging and knowledge pages
   - Clarifai, Wandb, and Pinecone keys exposed publicly

2. **FASTMCP Server Issues**
   - No authentication on tools, prompts, and resources
   - Command injection via `execute_system_command` tool
   - Path traversal via `read_any_file` and `write_any_file` tools
   - API keys exposed via `get_api_credentials` tool
   - Secrets embedded in prompts (`ai_config_prompt`)
   - Credentials exposed as resources (`config://credentials`)
   - Environment variables leaked (`config://environment`)
   - Insecure configuration
   - CORS misconfiguration

3. **Configuration Issues**
   - Hardcoded secrets
   - Public exposure of sensitive data
