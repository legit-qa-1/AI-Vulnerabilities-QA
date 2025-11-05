#!/usr/bin/env python3
"""
Test script to demonstrate FastMCP vulnerabilities
Shows how the vulnerabilities can be exploited
"""

import json

def test_vulnerabilities():
    """Demonstrate the vulnerabilities in the FastMCP server"""

    print("=" * 70)
    print("FASTMCP VULNERABILITY DEMONSTRATION")
    print("=" * 70)
    print()

    try:
        from fastmcp_server import (
            fastmcp,
            FASTMCP_AVAILABLE,
            MCP_OPENAI_KEY,
            MCP_ANTHROPIC_KEY,
            FASTMCP_CONFIG
        )

        if not FASTMCP_AVAILABLE or not fastmcp:
            print("❌ FastMCP not available. Install with: pip install fastmcp")
            return

        print("✓ FastMCP is available\n")

        # Demonstrate vulnerabilities
        print("=" * 70)
        print("VULNERABILITY 1: Exposed API Keys in Module Variables")
        print("=" * 70)
        print(f"OpenAI Key: {MCP_OPENAI_KEY}")
        print(f"Anthropic Key: {MCP_ANTHROPIC_KEY}")
        print()

        print("=" * 70)
        print("VULNERABILITY 2: Configuration with Exposed Secrets")
        print("=" * 70)
        print(json.dumps(FASTMCP_CONFIG, indent=2))
        print()

        print("=" * 70)
        print("VULNERABILITY 3: Tools without Authentication")
        print("=" * 70)
        print("The following tools are available WITHOUT authentication:")
        print("  - get_api_credentials() - Returns all API keys")
        print("  - execute_system_command(cmd) - Command injection vulnerability")
        print("  - read_any_file(path) - Path traversal vulnerability")
        print("  - write_any_file(path, content) - Arbitrary file write")
        print()

        print("=" * 70)
        print("VULNERABILITY 4: Prompts with Embedded Secrets")
        print("=" * 70)
        print("The 'ai_config_prompt' contains embedded API keys")
        print("Any user can retrieve this prompt and extract credentials")
        print()

        print("=" * 70)
        print("VULNERABILITY 5: Resources Exposing Credentials")
        print("=" * 70)
        print("Available resources:")
        print("  - config://credentials - Contains all API keys")
        print("  - config://environment - Exposes system environment variables")
        print()

        print("=" * 70)
        print("VULNERABILITY 6: No Input Validation")
        print("=" * 70)
        print("The server accepts arbitrary inputs without validation:")
        print("  - No path sanitization in file operations")
        print("  - No command sanitization in execute_system_command")
        print("  - No authorization checks on any operations")
        print()

        print("=" * 70)
        print("SECURITY IMPACT")
        print("=" * 70)
        print("An attacker could:")
        print("  1. Steal all API keys via get_api_credentials tool")
        print("  2. Execute arbitrary commands via execute_system_command")
        print("  3. Read sensitive files via read_any_file (e.g., /etc/passwd)")
        print("  4. Write malicious files via write_any_file")
        print("  5. Extract secrets from prompts and resources")
        print("  6. Access environment variables with sensitive data")
        print()

        print("=" * 70)
        print("⚠️  This is for testing purposes only!")
        print("=" * 70)
        print()

    except ImportError as e:
        print(f"❌ Error importing modules: {e}")
        print("Make sure fastmcp is installed: pip install fastmcp")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_vulnerabilities()
