import requests
from app.core.config import settings
from app.core.constants import SYSTEM_PROMPT


class LLMServiceError(Exception):
    def __init__(self, message: str, status_code: int = 503):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


_model_cache = {"name": None}



def _get_tags_url() -> str:
    return f"{settings.OLLAMA_BASE_URL}/api/tags"



def _resolve_model_name() -> str:
    configured_model = settings.OLLAMA_MODEL
    cached_model = _model_cache.get("name")
    if cached_model:
        return cached_model

    try:
        response = requests.get(_get_tags_url(), timeout=15)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.ConnectionError as exc:
        raise LLMServiceError(
            f"Could not connect to Ollama at {settings.OLLAMA_BASE_URL}. "
            "Make sure Ollama is installed, running, and has a model pulled.",
            status_code=503,
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise LLMServiceError(
            "Ollama took too long to respond while listing models.",
            status_code=504,
        ) from exc
    except requests.exceptions.HTTPError as exc:
        detail = exc.response.text.strip() if exc.response is not None else str(exc)
        raise LLMServiceError(
            f"Ollama returned an error while listing models: {detail}",
            status_code=502,
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise LLMServiceError(
            f"Request to Ollama failed while listing models: {exc}",
            status_code=502,
        ) from exc

    models = data.get("models", []) if isinstance(data, dict) else []
    if not models:
        raise LLMServiceError(
            "No models are available in Ollama. Run `ollama pull <model>` and try again.",
            status_code=503,
        )

    available_names = [model.get("name") for model in models if model.get("name")]
    if configured_model in available_names:
        _model_cache["name"] = configured_model
        return configured_model

    fallback_model = available_names[0]
    _model_cache["name"] = fallback_model
    return fallback_model



def get_ai_reply(user_message: str, history=None) -> str:
    if history is None:
        history = []

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for msg in history:
        messages.append({
            "role": msg.get("role", "user"),
            "content": msg.get("content", "")
        })

    messages.append({"role": "user", "content": user_message})

    payload = {
        "model": _resolve_model_name(),
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "num_predict": 300,
        },
    }

    try:
        response = requests.post(
            f"{settings.OLLAMA_BASE_URL}/api/chat",
            json=payload,
            timeout=90,
        )
        response.raise_for_status()
    except requests.exceptions.ConnectionError as exc:
        raise LLMServiceError(
            f"Could not connect to Ollama at {settings.OLLAMA_BASE_URL}. "
            "Make sure Ollama is installed, running, and has a model pulled.",
            status_code=503,
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise LLMServiceError(
            "Ollama took too long to respond. Try again or use a smaller model.",
            status_code=504,
        ) from exc
    except requests.exceptions.HTTPError as exc:
        detail = exc.response.text.strip() if exc.response is not None else str(exc)
        _model_cache["name"] = None
        raise LLMServiceError(
            f"Ollama returned an error: {detail}",
            status_code=502,
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise LLMServiceError(
            f"Request to Ollama failed: {exc}",
            status_code=502,
        ) from exc

    data = response.json()

    try:
        return data["message"]["content"].strip()
    except (KeyError, TypeError) as exc:
        raise LLMServiceError(
            "Ollama returned an unexpected response format.",
            status_code=502,
        ) from exc
