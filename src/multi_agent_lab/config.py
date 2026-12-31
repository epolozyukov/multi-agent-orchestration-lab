"""Project configuration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """Application configuration."""

    app_name: str = "Multi-Agent Orchestration Lab"
    version: str = "0.1.0"
    default_model_provider: str = "groq"
