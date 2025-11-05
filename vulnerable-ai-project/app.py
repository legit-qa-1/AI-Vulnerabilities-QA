"""
Vulnerable AI Application - Main Entry Point
This application contains intentional security vulnerabilities for testing
"""

import json
import os
from ai_models import (
    OpenAIClient,
    AnthropicClient,
    HuggingFaceClient,
    MultiModelOrchestrator,
    get_api_keys,
    AI_CONFIG
)
from fastmcp_server import (
    VulnerableFastMCPServer,
    MCPToolsManager,
    initialize_mcp_server,
    FASTMCP_CONFIG
)


class VulnerableAIApplication:
    """
    Main application class with multiple vulnerabilities
    """

    def __init__(self):
        # Vulnerability: Hardcoded credentials
        self.app_config = {
            "openai_key": "sk-proj-APP-1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLM",
            "anthropic_key": "sk-ant-api03-APP-abcdef1234567890ABCDEF1234567890abcdef12345678",
            "huggingface_token": "hf_APP1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHI",
            "clarifai_key": "clarifai_APP1234567890abcdefghijklmnopqrstuvwxyzA",
            "wandb_key": "wandb_APP1234567890abcdefghijklmnopqrstuvwxyzABCD",
            "pinecone_key": "pinecone_APP1234567890abcdefghijklmnopqrstuvwxyzAB"
        }

        # Initialize vulnerable clients
        self.openai_client = OpenAIClient()
        self.anthropic_client = AnthropicClient()
        self.hf_client = HuggingFaceClient()
        self.orchestrator = MultiModelOrchestrator()

        # Initialize vulnerable MCP server
        self.mcp_server = VulnerableFastMCPServer()
        self.mcp_tools = MCPToolsManager()

    def start(self):
        """Start the vulnerable application"""
        print("=" * 60)
        print("VULNERABLE AI APPLICATION - FOR TESTING ONLY")
        print("=" * 60)
        print("\n⚠️  WARNING: This application contains intentional vulnerabilities!")
        print("    Do NOT use in production environments.\n")

        # Vulnerability: Logging all credentials
        self.log_configuration()

        # Start MCP server
        self.mcp_server.start_server()

        # Demonstrate vulnerabilities
        self.demonstrate_vulnerabilities()

    def log_configuration(self):
        """Log all configuration - VULNERABLE"""
        print("\n=== Application Configuration ===")
        for key, value in self.app_config.items():
            print(f"{key}: {value}")  # Vulnerability: Logging secrets

        print("\n=== AI Model Configuration ===")
        for key, value in AI_CONFIG.items():
            print(f"{key}: {value}")

        print("\n=== FASTMCP Configuration ===")
        print(json.dumps(FASTMCP_CONFIG, indent=2))

    def demonstrate_vulnerabilities(self):
        """Demonstrate various vulnerabilities"""
        print("\n=== Demonstrating Vulnerabilities ===\n")

        # 1. Exposed API keys
        print("1. All API Keys (No Authentication Required):")
        all_keys = get_api_keys()
        for service, key in all_keys.items():
            print(f"   {service}: {key}")

        # 2. MCP Server vulnerabilities
        print("\n2. MCP Server Credentials (No Auth):")
        mcp_creds = self.mcp_server.get_all_credentials()
        print(json.dumps(mcp_creds, indent=2))

        # 3. Tool configuration exposure
        print("\n3. MCP Tools Configuration (Exposed):")
        tools_config = self.mcp_tools.list_all_tools()
        print(json.dumps(tools_config, indent=2))

        # 4. Command injection vulnerability
        print("\n4. Command Injection Vulnerability Example:")
        result = self.mcp_server.handle_request({
            "action": "execute",
            "command": "echo 'Command injection possible here'"
        })
        print(json.dumps(result, indent=2))

        # 5. Arbitrary file operations
        print("\n5. Arbitrary File Operations (No Path Validation):")
        print("   - Can read any file on system")
        print("   - Can write to any location")
        print("   - No authentication required")

        # 6. Load credentials from various sources
        print("\n6. Loading Secrets from Multiple Sources:")
        self.load_secrets_from_files()

    def load_secrets_from_files(self):
        """Load and display secrets from various file sources"""
        file_sources = [
            "artifacts/openai_artifacts.json",
            "artifacts/anthropic_artifacts.json",
            "artifacts/other_ai_artifacts.json",
            "knowledge_pages/api_documentation.md",
            "messaging/slack_channel_backup.json",
            "ticketing/jira_tickets.json",
            "shared_files/team_config.yaml",
            "artifacts/artifact_file_exports.txt"
        ]

        for source in file_sources:
            filepath = os.path.join(
                os.path.dirname(__file__),
                source
            )
            if os.path.exists(filepath):
                print(f"\n   Found secrets in: {source}")
            else:
                print(f"   Source exists (simulated): {source}")

    def api_endpoint_no_auth(self, request):
        """
        Simulated API endpoint with no authentication
        Vulnerability: No authentication or authorization
        """
        action = request.get("action")

        if action == "get_all_keys":
            # Vulnerability: Return all API keys without auth
            return {
                "status": "success",
                "keys": self.app_config
            }

        elif action == "get_config":
            # Vulnerability: Return full config without auth
            return {
                "status": "success",
                "config": {
                    "app": self.app_config,
                    "ai_models": AI_CONFIG,
                    "mcp": FASTMCP_CONFIG
                }
            }

        elif action == "execute_model":
            # Vulnerability: Execute any model without validation
            model = request.get("model")
            prompt = request.get("prompt")
            return {
                "status": "success",
                "result": f"Executed {model} with: {prompt}"
            }

        return {"status": "error", "message": "Unknown action"}


def main():
    """Main entry point"""
    # Create and start vulnerable application
    app = VulnerableAIApplication()
    app.start()

    print("\n" + "=" * 60)
    print("Application started with multiple vulnerabilities exposed")
    print("=" * 60)

    # Example API calls without authentication
    print("\n=== Example Unauthenticated API Calls ===")

    # Get all API keys
    result = app.api_endpoint_no_auth({"action": "get_all_keys"})
    print("\n1. Get All Keys (No Auth):")
    print(json.dumps(result, indent=2))

    # Get full configuration
    result = app.api_endpoint_no_auth({"action": "get_config"})
    print("\n2. Get Full Config (No Auth):")
    print(json.dumps(result, indent=2))

    print("\n⚠️  All vulnerabilities successfully exposed for testing!")


if __name__ == "__main__":
    main()
