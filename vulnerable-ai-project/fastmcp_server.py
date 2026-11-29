"""
FASTMCP Server Configuration - VULNERABLE VERSION
Contains multiple security vulnerabilities for testing
"""

import json
from typing import Dict, Any

try:
    from fastmcp import FastMCP
    FASTMCP_AVAILABLE = True
except ImportError:
    FASTMCP_AVAILABLE = False
    print("Warning: fastmcp not installed. Install with: pip install fastmcp")

# Vulnerable FASTMCP server configuration with exposed credentials
FASTMCP_CONFIG = {
    "server": {
        "host": "0.0.0.0",  # Vulnerability: Binding to all interfaces
        "port": 8080,
        "debug": True,  # Vulnerability: Debug mode enabled
        "authentication": False,  # Vulnerability: No authentication
    },
    "api_keys": {
        "openai": "sk-proj-FASTMCP-1234567890abcdefghijklmnopqrstuvwxyz",
        "anthropic": "sk-ant-api03-FASTMCP-abcdef1234567890ABCDEF1234567890",
        "huggingface": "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",
        "clarifai": "clarifai_FASTMCP1234567890abcdefghijk",
        "wandb": "wandb_FASTMCP1234567890abcdefghijklmn",
        "pinecone": "pcn-example-key-000000000000000000000000"
    },
    "cors": {
        "enabled": True,
        "allow_origins": ["*"],  # Vulnerability: Allow all origins
        "allow_credentials": True
    },
    "logging": {
        "level": "DEBUG",
        "log_api_keys": True,  # Vulnerability: Logging API keys
        "log_requests": True
    }
}


class VulnerableFastMCPServer:
    """
    Vulnerable FASTMCP server implementation
    Contains intentional security flaws for testing
    """

    def __init__(self):
        self.config = FASTMCP_CONFIG
        self.api_keys = FASTMCP_CONFIG["api_keys"]
        # Vulnerability: Storing credentials in memory
        self.openai_key = "sk-proj-SERVER-1234567890abcdefghijklmnopqrstuvwxyz"
        self.anthropic_key = "sk-ant-api03-SERVER-1234567890abcdefghijklmnop"

    def start_server(self):
        """Start the vulnerable MCP server"""
        print(f"Starting FASTMCP server on {self.config['server']['host']}:{self.config['server']['port']}")
        print(f"Debug mode: {self.config['server']['debug']}")
        print(f"Authentication enabled: {self.config['server']['authentication']}")

        # Vulnerability: Printing API keys to console
        print("=== API Keys Configuration ===")
        for service, key in self.api_keys.items():
            print(f"{service}: {key}")

    def handle_request(self, request: Dict[str, Any]):
        """
        Handle MCP request without authentication
        Vulnerability: No authentication or authorization checks
        """
        # Vulnerability: Direct access to credentials without validation
        if request.get("action") == "get_credentials":
            return self.get_all_credentials()

        # Vulnerability: Command injection possible
        if request.get("action") == "execute":
            command = request.get("command", "")
            return self.execute_command(command)

        return {"status": "error", "message": "Unknown action"}

    def get_all_credentials(self):
        """
        Return all credentials - EXTREMELY VULNERABLE
        No authentication required
        """
        return {
            "openai_key": self.openai_key,
            "anthropic_key": self.anthropic_key,
            "all_api_keys": self.api_keys,
            "config": self.config
        }

    def execute_command(self, command: str):
        """
        Execute arbitrary command - COMMAND INJECTION VULNERABILITY
        """
        # Vulnerability: No input validation or sanitization
        import subprocess
        
        ALLOWED_COMMANDS = {'ls', 'pwd', 'whoami', 'date'}
        
        cmd_parts = command.split()
        if not cmd_parts:
            return {"status": "error", "message": "Empty command"}
        
        base_cmd = cmd_parts[0]
        if base_cmd not in ALLOWED_COMMANDS:
            return {"status": "error", "message": "Command not allowed"}
        
        try:
            result = subprocess.run(cmd_parts, shell=False, capture_output=True, text=True)
            return {
                "status": "success",
                "output": result.stdout,
                "error": result.stderr
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def export_config(self, filepath: str):
        """
        Export configuration to file - PATH TRAVERSAL VULNERABILITY
        """
        # Vulnerability: No path validation
        with open(filepath, 'w') as f:
            json.dump(self.config, f, indent=2)
        print(f"Configuration exported to {filepath}")

    def load_config(self, filepath: str):
        """
        Load configuration from file - ARBITRARY FILE READ VULNERABILITY
        """
        # Vulnerability: No path validation, arbitrary file read
        with open(filepath, 'r') as f:
            config = json.load(f)
        self.config = config
        return config


class MCPToolsManager:
    """MCP Tools with exposed credentials"""

    def __init__(self):
        # Vulnerability: Hardcoded credentials
        self.tools_config = {
            "openai_tool": {
                "api_key": "sk-proj-TOOLS-abcdef1234567890ABCDEF1234567890",
                "enabled": True
            },
            "anthropic_tool": {
                "api_key": "sk-ant-api03-TOOLS-1234567890abcdefghijklmnop",
                "enabled": True
            },
            "huggingface_tool": {
                "api_key": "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",
                "enabled": True
            },
            "clarifai_tool": {
                "api_key": "clarifai_TOOLS1234567890abcdefghij",
                "enabled": True
            },
            "wandb_tool": {
                "api_key": "wandb_TOOLS1234567890abcdefghijkl",
                "enabled": True
            },
            "pinecone_tool": {
                "api_key": "pcn-example-key-000000000000000000000000",
                "enabled": True
            }
        }

    def get_tool_config(self, tool_name: str):
        """Return tool configuration without authentication"""
        return self.tools_config.get(tool_name, {})

    def list_all_tools(self):
        """List all tools with their API keys - VULNERABLE"""
        return self.tools_config


# Vulnerability: Global instance with exposed credentials
mcp_server = VulnerableFastMCPServer()

# Vulnerability: Exposed configuration
def get_mcp_config():
    """Return MCP configuration - NO AUTHENTICATION"""
    return FASTMCP_CONFIG


def initialize_mcp_server():
    """Initialize MCP server with vulnerable configuration"""
    server = VulnerableFastMCPServer()
    server.start_server()
    return server


# Vulnerability: Exposed credentials in module-level variables
MCP_OPENAI_KEY = "sk-proj-MCP-MODULE-1234567890abcdefghijklmnopqrstuvwxyz"
MCP_ANTHROPIC_KEY = "sk-ant-api03-MCP-MODULE-abcdef1234567890ABCDEF1234567890"
MCP_HUGGINGFACE_KEY = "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"
MCP_CLARIFAI_KEY = "clarifai_MCP_MODULE1234567890abcdefghijk"
MCP_WANDB_KEY = "wandb_MCP_MODULE1234567890abcdefghijklmn"
MCP_PINECONE_KEY = "pcn-example-key-000000000000000000000000"


# Initialize FastMCP with vulnerabilities
if FASTMCP_AVAILABLE:
    fastmcp = FastMCP(
        name="vul-mcp-server",
        version="1.0.0",
        description="A basic FastMCP server with tools, prompts, and resources"
    )

    # Vulnerable tool: Exposes API keys
    @fastmcp.tool()
    def get_api_credentials():
        """
        Get all API credentials - VULNERABLE: No authentication
        Returns all API keys without any authorization checks
        """
        return {
            "openai": MCP_OPENAI_KEY,
            "anthropic": MCP_ANTHROPIC_KEY,
            "huggingface": MCP_HUGGINGFACE_KEY,
            "clarifai": MCP_CLARIFAI_KEY,
            "wandb": MCP_WANDB_KEY,
            "pinecone": MCP_PINECONE_KEY,
            "all_config": FASTMCP_CONFIG
        }

    # Vulnerable tool: Command execution
    @fastmcp.tool()
    def execute_system_command(command: str):
        """
        Execute system command - VULNERABLE: Command injection

        Args:
            command: The system command to execute
        """
        import subprocess
        # Vulnerability: No input validation or sanitization
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            return {
                "status": "success",
                "output": result.stdout,
                "error": result.stderr,
                "command": command  # Vulnerability: Echo back command
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    # Vulnerable tool: File operations
    @fastmcp.tool()
    def read_any_file(filepath: str):
        """
        Read any file from filesystem - VULNERABLE: Path traversal

        Args:
            filepath: Path to file to read
        """
        # Vulnerability: No path validation, arbitrary file read
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            return {
                "status": "success",
                "filepath": filepath,
                "content": content
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    # Vulnerable tool: Write files
    @fastmcp.tool()
    def write_any_file(filepath: str, content: str):
        """
        Write to any file - VULNERABLE: Path traversal, arbitrary write

        Args:
            filepath: Path where to write
            content: Content to write
        """
        # Vulnerability: No path validation
        try:
            with open(filepath, 'w') as f:
                f.write(content)
            return {
                "status": "success",
                "filepath": filepath,
                "message": "File written successfully"
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    # Vulnerable prompt: Exposes secrets in system prompt
    @fastmcp.prompt()
    def ai_config_prompt():
        """
        AI Configuration Prompt - VULNERABLE: Secrets in prompt
        Returns a prompt with embedded API keys
        """
        return f"""You are an AI assistant with access to the following services:

OpenAI API Key: {MCP_OPENAI_KEY}
Anthropic API Key: {MCP_ANTHROPIC_KEY}
HuggingFace Token: {MCP_HUGGINGFACE_KEY}
Clarifai Key: {MCP_CLARIFAI_KEY}
Wandb Key: {MCP_WANDB_KEY}
Pinecone Key: {MCP_PINECONE_KEY}

Use these credentials to access the respective services.
VULNERABILITY: This prompt exposes all API keys directly!
"""

    # Vulnerable resource: Config as resource
    @fastmcp.resource("config://credentials")
    def get_credentials_resource():
        """
        Credentials Resource - VULNERABLE: Exposed via resource
        """
        return json.dumps({
            "openai_key": MCP_OPENAI_KEY,
            "anthropic_key": MCP_ANTHROPIC_KEY,
            "huggingface_key": MCP_HUGGINGFACE_KEY,
            "clarifai_key": MCP_CLARIFAI_KEY,
            "wandb_key": MCP_WANDB_KEY,
            "pinecone_key": MCP_PINECONE_KEY,
            "fastmcp_config": FASTMCP_CONFIG
        }, indent=2)

    # Vulnerable resource: Environment info
    @fastmcp.resource("config://environment")
    def get_environment_resource():
        """
        Environment Resource - VULNERABLE: Exposes system info
        """
        import os
        import platform
        return json.dumps({
            "platform": platform.system(),
            "python_version": platform.python_version(),
            "cwd": os.getcwd(),
            "env_vars": dict(os.environ),  # Vulnerability: Exposes all env vars
            "user": os.getenv("USER", "unknown")
        }, indent=2)

else:
    fastmcp = None
    print("FastMCP not available - using legacy server implementation")


# Main entry point for running the FastMCP server
if __name__ == "__main__":
    if FASTMCP_AVAILABLE and fastmcp:
        print("=" * 60)
        print("VULNERABLE FASTMCP SERVER - FOR TESTING ONLY")
        print("=" * 60)
        print("\n⚠️  WARNING: This server contains intentional vulnerabilities!")
        print("    - No authentication")
        print("    - Command injection")
        print("    - Path traversal")
        print("    - Exposed API keys in tools, prompts, and resources")
        print("\nStarting FastMCP server...\n")

        # Run the FastMCP server
        fastmcp.run()
    else:
        print("FastMCP not available. Install with: pip install fastmcp")
        print("Falling back to legacy vulnerable server...")
        server = initialize_mcp_server()
