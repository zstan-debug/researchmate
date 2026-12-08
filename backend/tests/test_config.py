from app.core.config import Settings, get_settings


def test_default_settings():
    settings = get_settings()
    assert settings.app_name == "ResearchMate"
    assert settings.embedding_model == "bge-m3"
    assert settings.embedding_dim == 1024
    assert settings.max_upload_size_mb == 50


def test_settings_singleton():
    assert get_settings() is get_settings()


def test_env_override(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    settings = Settings()
    assert settings.log_level == "DEBUG"
