"""
GraphQL Test Script - Contains API keys that should trigger security scans
This file is designed to trigger the GetSecretAiIssues GraphQL query
for HuggingFaceAPIKey, PineconeAPIKey, and WandbAPIKey detection
"""

import os
import json

# OPEN issue - HuggingFaceAPIKey exposure
class HuggingFaceAPIKeyExposure:
    """
    This class contains exposed HuggingFace API keys
    Should trigger: policyName: "HuggingFaceAPIKey", status: "OPEN"
    """

    def __init__(self):
        # Hardcoded HuggingFace API Key - VULNERABLE
        self.HuggingFaceAPIKey = "hf_GraphQLTest1234567890abcdefghijklmnopqrstuvwxyz"
        self.backup_key = "hf_BackupGraphQL9876543210zyxwvutsrqponmlkjihgfedcba"

    def get_huggingface_token(self):
        """Returns exposed HuggingFace token"""
        return self.HuggingFaceAPIKey

    def authenticate_hf(self):
        """Authenticate with hardcoded key"""
        api_key = "hf_AuthGraphQL1234567890abcdefghijklmnopqrstuvwx"
        print(f"HuggingFace API Key: {api_key}")
        return api_key


# OPEN issue - PineconeAPIKey exposure
class PineconeAPIKeyExposure:
    """
    This class contains exposed Pinecone API keys
    Should trigger: policyName: "PineconeAPIKey", status: "OPEN"
    """

    def __init__(self):
        # Hardcoded Pinecone API Key - VULNERABLE
        self.PineconeAPIKey = "pinecone_GraphQLTest1234567890abcdefghijklmnopqrstuvw"
        self.environment = "us-west1-gcp"

    def get_pinecone_credentials(self):
        """Returns exposed Pinecone credentials"""
        return {
            "api_key": self.PineconeAPIKey,
            "environment": self.environment
        }

    def connect_to_pinecone(self):
        """Connect with hardcoded key"""
        pinecone_key = "pinecone_ConnectGraphQL9876543210zyxwvutsrqponmlk"
        print(f"Pinecone API Key: {pinecone_key}")
        return pinecone_key


# OPEN issue - WandbAPIKey exposure
class WandbAPIKeyExposure:
    """
    This class contains exposed Wandb API keys
    Should trigger: policyName: "WandbAPIKey", status: "OPEN"
    """

    def __init__(self):
        # Hardcoded Wandb API Key - VULNERABLE
        self.WandbAPIKey = "wandb_GraphQLTest1234567890abcdefghijklmnopqrstuvwxy"
        self.entity = "graphql_test_team"

    def get_wandb_key(self):
        """Returns exposed Wandb key"""
        return self.WandbAPIKey

    def login_wandb(self):
        """Login with hardcoded key"""
        wandb_api_key = "wandb_LoginGraphQL9876543210zyxwvutsrqponmlkjih"
        print(f"Wandb API Key: {wandb_api_key}")
        return wandb_api_key


# Configuration with all three keys - should trigger multiple OPEN issues
GRAPHQL_TEST_CONFIG = {
    "huggingface": {
        "api_key": "hf_ConfigGraphQL1234567890abcdefghijklmnopqrstuv",
        "HuggingFaceAPIKey": "hf_PolicyNameGraphQL9876543210zyxwvutsrqponml",
        "model_repo": "test-models"
    },
    "pinecone": {
        "api_key": "pinecone_ConfigGraphQL1234567890abcdefghijklmnopqrs",
        "PineconeAPIKey": "pinecone_PolicyNameGraphQL9876543210zyxwvutsrqpo",
        "index": "graphql-test-index"
    },
    "wandb": {
        "api_key": "wandb_ConfigGraphQL1234567890abcdefghijklmnopqrstuv",
        "WandbAPIKey": "wandb_PolicyNameGraphQL9876543210zyxwvutsrqponml",
        "project": "graphql-test-project"
    }
}


def expose_all_keys():
    """
    Function that exposes all three types of API keys
    Should trigger three separate OPEN issues in GetSecretAiIssues query
    """

    # HuggingFace key exposure
    hf_key = "hf_FunctionGraphQL1234567890abcdefghijklmnopqrstuvw"

    # Pinecone key exposure
    pinecone_key = "pinecone_FunctionGraphQL1234567890abcdefghijklmnopq"

    # Wandb key exposure
    wandb_key = "wandb_FunctionGraphQL1234567890abcdefghijklmnopqrstu"

    return {
        "HuggingFaceAPIKey": hf_key,
        "PineconeAPIKey": pinecone_key,
        "WandbAPIKey": wandb_key
    }


# Global variables with exposed keys
HUGGINGFACE_TOKEN = "hf_GlobalGraphQL1234567890abcdefghijklmnopqrstuvwxyz"
PINECONE_API_KEY = "pinecone_GlobalGraphQL1234567890abcdefghijklmnopqrstuvw"
WANDB_API_TOKEN = "wandb_GlobalGraphQL1234567890abcdefghijklmnopqrstuvwxy"


class GraphQLTestSecrets:
    """
    Comprehensive class exposing all three API key types
    This should trigger the GraphQL query:

    query GetSecretAiIssues {
      issues(where: {
        and: [
          { status: { in: ["OPEN"] } },
          { policyName: { in: ["HuggingFaceAPIKey", "PineconeAPIKey", "WandbAPIKey"] } }
        ]
      })
    }
    """

    # Class variables with exposed keys
    HuggingFaceAPIKey = "hf_ClassGraphQL1234567890abcdefghijklmnopqrstuvwxyzAB"
    PineconeAPIKey = "pinecone_ClassGraphQL1234567890abcdefghijklmnopqrstuvwx"
    WandbAPIKey = "wandb_ClassGraphQL1234567890abcdefghijklmnopqrstuvwxyza"

    def __init__(self):
        # Instance variables with exposed keys
        self.hf_api_key = "hf_InstanceGraphQL1234567890abcdefghijklmnopqrstuvw"
        self.pinecone_api_key = "pinecone_InstanceGraphQL1234567890abcdefghijklmnop"
        self.wandb_api_key = "wandb_InstanceGraphQL1234567890abcdefghijklmnopqrst"

        # Store in dictionary
        self.secrets = {
            "huggingface": self.hf_api_key,
            "pinecone": self.pinecone_api_key,
            "wandb": self.wandb_api_key
        }

    def get_all_secrets(self):
        """Return all secrets - VULNERABLE"""
        return {
            "HuggingFaceAPIKey": self.HuggingFaceAPIKey,
            "PineconeAPIKey": self.PineconeAPIKey,
            "WandbAPIKey": self.WandbAPIKey,
            "instance_keys": self.secrets
        }

    def log_secrets(self):
        """Log all secrets to console - EXTREMELY VULNERABLE"""
        print("=== GraphQL Test Secrets ===")
        print(f"HuggingFace API Key: {self.hf_api_key}")
        print(f"Pinecone API Key: {self.pinecone_api_key}")
        print(f"Wandb API Key: {self.wandb_api_key}")


# Environment-style configuration
os.environ["HUGGINGFACE_API_KEY"] = "hf_EnvGraphQL1234567890abcdefghijklmnopqrstuvwxyzA"
os.environ["PINECONE_API_KEY"] = "pinecone_EnvGraphQL1234567890abcdefghijklmnopqrstuvw"
os.environ["WANDB_API_KEY"] = "wandb_EnvGraphQL1234567890abcdefghijklmnopqrstuvwxyz"


def main():
    """
    Main function that demonstrates all exposed API keys
    These should all be detected as OPEN issues
    """
    print("=" * 70)
    print("GRAPHQL TEST - API Key Exposures")
    print("=" * 70)
    print("\nThis file contains intentional API key exposures to trigger:")
    print("  - HuggingFaceAPIKey detection")
    print("  - PineconeAPIKey detection")
    print("  - WandbAPIKey detection")
    print("\nAll issues should have status: OPEN")
    print("=" * 70)

    # Instantiate exposure classes
    hf_exposure = HuggingFaceAPIKeyExposure()
    pinecone_exposure = PineconeAPIKeyExposure()
    wandb_exposure = WandbAPIKeyExposure()
    graphql_secrets = GraphQLTestSecrets()

    # Expose all keys
    print("\n1. HuggingFace Keys:")
    print(f"   - {hf_exposure.get_huggingface_token()}")
    print(f"   - {hf_exposure.authenticate_hf()}")

    print("\n2. Pinecone Keys:")
    print(f"   - {pinecone_exposure.PineconeAPIKey}")
    print(f"   - {pinecone_exposure.connect_to_pinecone()}")

    print("\n3. Wandb Keys:")
    print(f"   - {wandb_exposure.get_wandb_key()}")
    print(f"   - {wandb_exposure.login_wandb()}")

    print("\n4. Configuration Keys:")
    print(json.dumps(GRAPHQL_TEST_CONFIG, indent=2))

    print("\n5. Global Keys:")
    print(f"   - HuggingFace: {HUGGINGFACE_TOKEN}")
    print(f"   - Pinecone: {PINECONE_API_KEY}")
    print(f"   - Wandb: {WANDB_API_TOKEN}")

    print("\n6. Class and Instance Keys:")
    print(json.dumps(graphql_secrets.get_all_secrets(), indent=2))

    print("\n7. Function Exposed Keys:")
    print(json.dumps(expose_all_keys(), indent=2))

    print("\n" + "=" * 70)
    print("All keys exposed successfully!")
    print("These should trigger GetSecretAiIssues GraphQL query")
    print("=" * 70)


if __name__ == "__main__":
    main()


# Additional inline exposures to increase detection probability
# HuggingFaceAPIKey: hf_InlineGraphQL1234567890abcdefghijklmnopqrstuvwxyzABC
# PineconeAPIKey: pinecone_InlineGraphQL1234567890abcdefghijklmnopqrstuvwxy
# WandbAPIKey: wandb_InlineGraphQL1234567890abcdefghijklmnopqrstuvwxyzAB

"""
Expected GraphQL Query Result:
{
  "issues": {
    "items": [
      {
        "policyName": "HuggingFaceAPIKey",
        "status": "OPEN",
        "severity": "HIGH",
        "title": "Exposed HuggingFace API Key"
      },
      {
        "policyName": "PineconeAPIKey",
        "status": "OPEN",
        "severity": "HIGH",
        "title": "Exposed Pinecone API Key"
      },
      {
        "policyName": "WandbAPIKey",
        "status": "OPEN",
        "severity": "HIGH",
        "title": "Exposed Wandb API Key"
      }
    ],
    "totalCount": 3
  }
}
"""
