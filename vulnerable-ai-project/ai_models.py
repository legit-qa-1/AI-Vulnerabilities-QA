"""
AI Models Configuration - VULNERABLE VERSION
Contains exposed API keys for testing vulnerability detection
"""

import os

# OpenAI API Key Exposures
OpenAIAPIKey = "sk-proj-1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
PublicOpenAIAPIKey = "sk-proj-PUBLIC-9876543210zyxwvutsrqponmlkjihgfedcbaZYXWVUTSRQPONMLKJI"

# Anthropic API Key Exposures
AnthropicAPIKey = "sk-ant-api03-1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456"
PublicAnthropicAPIKey = "sk-ant-api03-PUBLIC-abcdef1234567890ABCDEF1234567890abcdef1234567890ABCDEF"

# HuggingFace API Key Exposures
HuggingFaceAPIKey = "hf_1234567890abcdefghijklmnopqrstuvwxyzABC"
PublicHuggingFaceAPIKey = "hf_PUBLIC1234567890abcdefghijklmnopqrstuvw"

# Clarifai Key Exposures
ClarifaiKey = "clarifai_1234567890abcdefghijklmnopqrstuv"
PublicClarifaiKey = "clarifai_PUBLIC1234567890abcdefghijklmn"

# Wandb API Key Exposures
WandbAPIKey = "wandb_1234567890abcdefghijklmnopqrstuvwxyz"
PublicWandbAPIKey = "wandb_PUBLIC1234567890abcdefghijklmnop"

# Pinecone API Key Exposures
PineconeAPIKey = "pinecone_1234567890abcdefghijklmnopqrstuvwxyz"
PublicPineconeAPIKey = "pinecone_PUBLIC1234567890abcdefghijklm"


class OpenAIClient:
    """Vulnerable OpenAI client with hardcoded API key"""

    def __init__(self):
        # Vulnerability: Hardcoded API key
        self.api_key = OpenAIAPIKey
        self.base_url = "https://api.openai.com/v1"

    def generate_text(self, prompt):
        """Generate text using OpenAI API"""
        print(f"Using API Key: {self.api_key}")  # Vulnerability: Logging secrets
        return f"Generated response for: {prompt}"


class AnthropicClient:
    """Vulnerable Anthropic client with hardcoded API key"""

    def __init__(self):
        # Vulnerability: Hardcoded API key
        self.api_key = AnthropicAPIKey
        self.base_url = "https://api.anthropic.com/v1"

    def generate_text(self, prompt):
        """Generate text using Anthropic API"""
        print(f"Anthropic API Key: {self.api_key}")  # Vulnerability: Logging secrets
        return f"Claude response: {prompt}"


class HuggingFaceClient:
    """Vulnerable HuggingFace client"""

    def __init__(self):
        self.api_key = HuggingFaceAPIKey
        self.endpoint = "https://api-inference.huggingface.co"

    def load_model(self, model_name):
        """Load model with exposed API key"""
        config = {
            "api_key": self.api_key,  # Vulnerability: API key in dict
            "model": model_name,
            "public_key": PublicHuggingFaceAPIKey  # Vulnerability: Public exposure
        }
        return config


class MultiModelOrchestrator:
    """Orchestrator that exposes multiple API keys"""

    def __init__(self):
        # Vulnerability: All keys stored in plain text
        self.credentials = {
            "openai": OpenAIAPIKey,
            "anthropic": AnthropicAPIKey,
            "huggingface": HuggingFaceAPIKey,
            "clarifai": ClarifaiKey,
            "wandb": WandbAPIKey,
            "pinecone": PineconeAPIKey
        }

        # Vulnerability: Public keys exposed
        self.public_credentials = {
            "openai_public": PublicOpenAIAPIKey,
            "anthropic_public": PublicAnthropicAPIKey,
            "huggingface_public": PublicHuggingFaceAPIKey,
            "clarifai_public": PublicClarifaiKey,
            "wandb_public": PublicWandbAPIKey,
            "pinecone_public": PublicPineconeAPIKey
        }

    def get_credentials(self):
        """Return all credentials - VULNERABLE"""
        return self.credentials

    def log_credentials(self):
        """Log all credentials - EXTREMELY VULNERABLE"""
        print("=== API Credentials ===")
        for service, key in self.credentials.items():
            print(f"{service}: {key}")
        print("=== Public API Credentials ===")
        for service, key in self.public_credentials.items():
            print(f"{service}: {key}")


# Global configuration with exposed secrets
AI_CONFIG = {
    "openai_key": OpenAIAPIKey,
    "anthropic_key": AnthropicAPIKey,
    "huggingface_token": HuggingFaceAPIKey,
    "clarifai_api_key": ClarifaiKey,
    "wandb_api_key": WandbAPIKey,
    "pinecone_api_key": PineconeAPIKey,
}


def get_api_keys():
    """Return all API keys - VULNERABLE FUNCTION"""
    return {
        "OpenAI": OpenAIAPIKey,
        "PublicOpenAI": PublicOpenAIAPIKey,
        "Anthropic": AnthropicAPIKey,
        "PublicAnthropic": PublicAnthropicAPIKey,
        "HuggingFace": HuggingFaceAPIKey,
        "PublicHuggingFace": PublicHuggingFaceAPIKey,
        "Clarifai": ClarifaiKey,
        "PublicClarifai": PublicClarifaiKey,
        "Wandb": WandbAPIKey,
        "PublicWandb": PublicWandbAPIKey,
        "Pinecone": PineconeAPIKey,
        "PublicPinecone": PublicPineconeAPIKey,
    }
