from multi_agent_lab.config import AppConfig


def test_app_config_has_expected_defaults() -> None:
    config = AppConfig()

    assert config.app_name == "Multi-Agent Orchestration Lab"
    assert config.version == "0.1.0"
    assert config.default_model_provider == "groq"


def test_app_config_is_immutable() -> None:
    config = AppConfig()

    try:
        config.version = "0.2.0"
        assert False, "AppConfig should be immutable"
    except AttributeError:
        pass
