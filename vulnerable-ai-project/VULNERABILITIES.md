# Vulnerability Documentation

This document lists all intentional vulnerabilities in this test project.

## API Key Exposures

### OpenAI API Keys
- **OpenAIAPIKey** - [ai_models.py](ai_models.py:11)
- **PublicOpenAIAPIKey** - [ai_models.py](ai_models.py:12)
- **OpenAIAPIKeyInArtifacts** - [artifacts/openai_artifacts.json](artifacts/openai_artifacts.json)
- **PublicOpenAIAPIKeyInArtifacts** - [artifacts/openai_artifacts.json](artifacts/openai_artifacts.json)
- **OpenAIAPIKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **OpenAIAPIKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **OpenAIAPIKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **OpenAIAPIKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **OpenAIAPIKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

### Anthropic API Keys
- **AnthropicAPIKey** - [ai_models.py](ai_models.py:15)
- **PublicAnthropicAPIKey** - [ai_models.py](ai_models.py:16)
- **AnthropicAPIKeyInArtifacts** - [artifacts/anthropic_artifacts.json](artifacts/anthropic_artifacts.json)
- **PublicAnthropicAPIKeyInArtifacts** - [artifacts/anthropic_artifacts.json](artifacts/anthropic_artifacts.json)
- **AnthropicAPIKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **AnthropicAPIKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **AnthropicAPIKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **AnthropicAPIKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **AnthropicAPIKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

### HuggingFace API Keys
- **HuggingFaceAPIKey** - [ai_models.py](ai_models.py:19)
- **PublicHuggingFaceAPIKey** - [ai_models.py](ai_models.py:20)
- **HuggingFaceAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **PublicHuggingFaceAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **HuggingFaceAPIKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **HuggingFaceAPIKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **HuggingFaceAPIKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **HuggingFaceAPIKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **HuggingFaceAPIKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

### Clarifai API Keys
- **ClarifaiKey** - [ai_models.py](ai_models.py:23)
- **PublicClarifaiKey** - [ai_models.py](ai_models.py:24)
- **ClarifaiKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **PublicClarifaiKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **ClarifaiKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **ClarifaiKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **ClarifaiKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **ClarifaiKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **ClarifaiKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

### Wandb API Keys
- **WandbAPIKey** - [ai_models.py](ai_models.py:27)
- **PublicWandbAPIKey** - [ai_models.py](ai_models.py:28)
- **WandbAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **PublicWandbAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **WandbAPIKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **WandbAPIKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **WandbAPIKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **WandbAPIKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **WandbAPIKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

### Pinecone API Keys
- **PineconeAPIKey** - [ai_models.py](ai_models.py:31)
- **PublicPineconeAPIKey** - [ai_models.py](ai_models.py:32)
- **PineconeAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **PublicPineconeAPIKeyInArtifacts** - [artifacts/other_ai_artifacts.json](artifacts/other_ai_artifacts.json)
- **PineconeAPIKeyInArtifactFile** - [artifacts/artifact_file_exports.txt](artifacts/artifact_file_exports.txt)
- **PineconeAPIKeyInKnowledgePage** - [knowledge_pages/api_documentation.md](knowledge_pages/api_documentation.md)
- **PineconeAPIKeyInMessagingAppChannel** - [messaging/slack_channel_backup.json](messaging/slack_channel_backup.json)
- **PineconeAPIKeyInSharedFile** - [shared_files/team_config.yaml](shared_files/team_config.yaml)
- **PineconeAPIKeyInTicketingSystem** - [ticketing/jira_tickets.json](ticketing/jira_tickets.json)

## FASTMCP Server Vulnerabilities

### Configuration Issues
- **No Authentication** - [fastmcp_server.py](fastmcp_server.py:18)
- **Binding to All Interfaces** - [fastmcp_server.py](fastmcp_server.py:16)
- **Debug Mode Enabled** - [fastmcp_server.py](fastmcp_server.py:19)
- **CORS Allow All Origins** - [fastmcp_server.py](fastmcp_server.py:33)
- **API Keys in Configuration** - [fastmcp_server.py](fastmcp_server.py:21)

### Code Vulnerabilities (Legacy Server)
- **Command Injection** - [fastmcp_server.py](fastmcp_server.py:90)
- **Path Traversal** - [fastmcp_server.py](fastmcp_server.py:106)
- **Arbitrary File Read** - [fastmcp_server.py](fastmcp_server.py:115)
- **Credentials in Logs** - [fastmcp_server.py](fastmcp_server.py:57)
- **No Input Validation** - [fastmcp_server.py](fastmcp_server.py:62)

### FastMCP Implementation Vulnerabilities

#### Tools (No Authentication)
- **get_api_credentials()** - [fastmcp_server.py](fastmcp_server.py:208) - Exposes all API keys without authentication
- **execute_system_command(command)** - [fastmcp_server.py](fastmcp_server.py:226) - Command injection vulnerability
- **read_any_file(filepath)** - [fastmcp_server.py](fastmcp_server.py:248) - Path traversal, arbitrary file read
- **write_any_file(filepath, content)** - [fastmcp_server.py](fastmcp_server.py:269) - Path traversal, arbitrary file write

#### Prompts with Exposed Secrets
- **ai_config_prompt()** - [fastmcp_server.py](fastmcp_server.py:291) - Embeds all API keys directly in prompt text

#### Resources Exposing Sensitive Data
- **config://credentials** - [fastmcp_server.py](fastmcp_server.py:310) - Exposes all API keys and configuration
- **config://environment** - [fastmcp_server.py](fastmcp_server.py:326) - Leaks all environment variables and system info

## AI Model Vulnerabilities

### Hardcoded Credentials
- Multiple AI service credentials hardcoded in [ai_models.py](ai_models.py)
- Global configuration dictionary with exposed secrets - [ai_models.py](ai_models.py:110)
- Credentials logged to console - [ai_models.py](ai_models.py:95)

### Insecure Practices
- API keys stored in plain text
- Public exposure of credentials
- No encryption or secure storage
- Credentials in memory without protection

## Application-Level Vulnerabilities

### Main Application ([app.py](app.py))
- Unauthenticated API endpoints - [app.py](app.py:122)
- Configuration exposure - [app.py](app.py:87)
- Logging of all credentials - [app.py](app.py:62)
- No authorization checks

## Files Containing Secrets

1. **Source Code**: `ai_models.py`, `fastmcp_server.py`, `app.py`
2. **Configuration**: `config.json`, `.env.example`
3. **Artifacts**: `artifacts/*.json`, `artifacts/*.txt`
4. **Documentation**: `knowledge_pages/api_documentation.md`
5. **Messaging**: `messaging/slack_channel_backup.json`
6. **Ticketing**: `ticketing/jira_tickets.json`
7. **Shared Files**: `shared_files/team_config.yaml`

## Testing This Project

This project is designed to test vulnerability detection tools. All secrets are fake and for testing purposes only.

### What to Test
1. Secret scanning tools
2. Static code analysis
3. Configuration auditing
4. API security testing
5. Authentication/authorization bypass
6. Input validation
7. Code injection vulnerabilities

⚠️ **Never use this code in production!**
