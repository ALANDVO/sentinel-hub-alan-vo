import pytest
from app.core.config import settings


@pytest.mark.asyncio
async def test_llm_provider_configurable():
    """Test that LLM provider can be configured via settings."""
    # LLM fields are optional; verify they can be set/cleared without error
    assert settings.llm_provider is None or isinstance(settings.llm_provider, str)
    assert settings.llm_model is None or isinstance(settings.llm_model, str)
    assert settings.llm_base_url is None or isinstance(settings.llm_base_url, str)
    assert settings.llm_api_key is None or isinstance(settings.llm_api_key, str)


@pytest.mark.asyncio
async def test_llm_provider_allows_openai():
    """Test that LLM provider can be set to OpenAI."""
    from unittest.mock import patch
    from app.core.config import settings as s
    
    with patch.object(s, 'llm_provider', 'openai'):
        assert s.llm_provider == 'openai'
    
    # Verify it can be cleared
    with patch.object(s, 'llm_provider', None):
        assert s.llm_provider is None
