import os
from typing import Optional
from langchain_google_genai import ChatGoogleGenerativeAI


def _to_bool(value: str) -> bool:
    return str(value).lower() in ("true", "1", "yes")


def create_llm(
    model: str,
    temperature: float = 0.0,
    max_tokens: Optional[int] = None,
    **kwargs
):
    """
    Create Gemini LLM with:
    - API key OR Vertex AI
    - configurable parameters via function args
    """

    use_vertex = _to_bool(os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "false"))
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    project = os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GOOGLE_CLOUD_LOCATION", "global")

    # 🔹 common params
    common_kwargs = {
        "model": model,
        "temperature": temperature,
        **kwargs  # 👈 allows extra params like top_p, top_k
    }

    if max_tokens:
        common_kwargs["max_output_tokens"] = max_tokens

    # =========================
    # 🔥 Vertex AI
    # =========================
    if use_vertex:
        print("☁️ Using Vertex AI backend")

        if not project:
            raise ValueError("GOOGLE_CLOUD_PROJECT required for Vertex AI")

        if api_key:
            print("🔑 Vertex AI + API Key")
            return ChatGoogleGenerativeAI(
                google_api_key=api_key,
                project=project,
                location=location,
                vertexai=True,
                **common_kwargs,
            )

        print("🔐 Vertex AI + ADC")
        return ChatGoogleGenerativeAI(
            project=project,
            location=location,
            vertexai=True,
            **common_kwargs,
        )

    # =========================
    # 🔥 Gemini API
    # =========================
    print("🌐 Using Gemini Developer API")

    if not api_key:
        raise ValueError("API key required")

    return ChatGoogleGenerativeAI(
        google_api_key=api_key,
        **common_kwargs,
    )