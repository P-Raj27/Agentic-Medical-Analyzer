import os
from strands.models.gemini import GeminiModel
from dotenv import load_dotenv
from bedrock_agentcore.identity.auth import requires_api_key

@requires_api_key(provider_name=os.getenv("BEDROCK_AGENTCORE_MODEL_PROVIDER_API_KEY_NAME", ""))
def agentcore_identity_api_key_provider(api_key: str) -> str:
    return api_key

def _get_api_key() -> str:
    """
    Uses AgentCore Identity for API key management in deployed environments,
    and falls back to .env file for local development.
    """
    if os.getenv("LOCAL_DEV") == "1":
        load_dotenv(".env.local")
        return os.getenv("GEMINI_API_KEY")
    else:
        return agentcore_identity_api_key_provider()

MODEL_ID = "gemini-2.0-flash-lite"

def load_model() -> GeminiModel:
    """
    Get authenticated Gemini model client.
    """
    return GeminiModel(
        client_args={"api_key": "AIzaSyCDkJW9WeL8vzV1LueZfwZ9Pcp_WxnVrMU"},
        model_id=MODEL_ID,
    )