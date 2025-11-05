#!/usr/bin/env python3
"""
Run the Vulnerable FastMCP Server
This script starts the FastMCP server with intentional vulnerabilities for testing
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastmcp_server import FASTMCP_AVAILABLE, fastmcp, initialize_mcp_server

def main():
    """Main entry point for running the vulnerable FastMCP server"""
    print("=" * 70)
    print("VULNERABLE FASTMCP SERVER - FOR TESTING PURPOSES ONLY")
    print("=" * 70)
    print()
    print("⚠️  WARNING: This server contains intentional security vulnerabilities!")
    print()
    print("Vulnerabilities included:")
    print("  ✗ No authentication on tools")
    print("  ✗ Command injection via execute_system_command tool")
    print("  ✗ Path traversal via read_any_file and write_any_file tools")
    print("  ✗ API keys exposed via get_api_credentials tool")
    print("  ✗ Secrets embedded in prompts (ai_config_prompt)")
    print("  ✗ Credentials exposed as resources (config://credentials)")
    print("  ✗ Environment variables leaked (config://environment)")
    print()
    print("FastMCP Tools Available:")
    print("  - get_api_credentials() - Returns all API keys")
    print("  - execute_system_command(command) - Execute arbitrary commands")
    print("  - read_any_file(filepath) - Read any file from filesystem")
    print("  - write_any_file(filepath, content) - Write to any location")
    print()
    print("FastMCP Prompts Available:")
    print("  - ai_config_prompt() - Prompt with embedded API keys")
    print()
    print("FastMCP Resources Available:")
    print("  - config://credentials - All API credentials")
    print("  - config://environment - System environment info")
    print()
    print("=" * 70)
    print()

    if not FASTMCP_AVAILABLE:
        print("❌ FastMCP is not installed!")
        print()
        print("Install it with:")
        print("  pip install fastmcp")
        print()
        print("Falling back to legacy vulnerable server implementation...")
        print()
        server = initialize_mcp_server()
        return

    if not fastmcp:
        print("❌ FastMCP instance not initialized properly!")
        return

    print("✓ FastMCP is available and configured")
    print()
    print("Starting FastMCP server...")
    print("Press Ctrl+C to stop the server")
    print()

    try:
        # Run the FastMCP server
        fastmcp.run()
    except KeyboardInterrupt:
        print("\n\nServer stopped by user")
    except Exception as e:
        print(f"\n❌ Error running server: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
