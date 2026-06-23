"""
Configuration system for evo-CDer.

Loads from config.yaml (project-local or ~/.evocder/), environment variables, and CLI flags.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# Load .env at import time
load_dotenv()

# Default config paths
DEFAULT_CONFIG_DIR = Path.home() / ".evocder"
DEFAULT_CONFIG_PATH = DEFAULT_CONFIG_DIR / "config.yaml"


class LLMConfig(BaseModel):
    """LLM provider configuration."""

    provider: str = "openrouter"  # openrouter, anthropic, openai, deepseek, google, local
    model: str = "anthropic/claude-sonnet-4"
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    temperature: float = 0.7
    max_tokens: int = 4096


class SearchConfig(BaseModel):
    """Literature search configuration."""

    engine: str = "tavily"  # tavily, semantic_scholar, pubmed, crossref, custom
    api_key: Optional[str] = None
    max_results: int = 20
    cd_database_path: Optional[str] = None  # path to local CD database


class AppConfig(BaseModel):
    """Top-level application configuration."""

    llm: LLMConfig = Field(default_factory=LLMConfig)
    search: SearchConfig = Field(default_factory=SearchConfig)
    workdir: str = str(Path.cwd())
    verbose: bool = False
    auto_approve: bool = False

    @classmethod
    def from_yaml(cls, path: str | Path) -> "AppConfig":
        """Load config from a YAML file."""
        path = Path(path)
        if not path.exists():
            return cls()
        with open(path) as f:
            data = yaml.safe_load(f) or {}
        return cls(**data)

    @classmethod
    def from_env(cls) -> "AppConfig":
        """Load config from environment variables."""
        return cls(
            llm=LLMConfig(
                provider=os.getenv("EVOCDER_LLM_PROVIDER", "openrouter"),
                model=os.getenv("EVOCDER_LLM_MODEL", "anthropic/claude-sonnet-4"),
                api_key=os.getenv("EVOCDER_LLM_API_KEY"),
                base_url=os.getenv("EVOCDER_LLM_BASE_URL"),
            ),
            search=SearchConfig(
                engine=os.getenv("EVOCDER_SEARCH_ENGINE", "tavily"),
                api_key=os.getenv("EVOCDER_SEARCH_API_KEY"),
                cd_database_path=os.getenv("EVOCDER_CD_DB_PATH"),
            ),
            verbose=os.getenv("EVOCDER_VERBOSE", "").lower() == "true",
            auto_approve=os.getenv("EVOCDER_AUTO_APPROVE", "").lower() == "true",
        )

    @classmethod
    def load(cls, config_path: str | Path | None = None) -> "AppConfig":
        """Load config with priority: YAML > env > defaults."""
        # Start with env
        config = cls.from_env()

        # Override with YAML if exists
        if config_path:
            yaml_config = cls.from_yaml(config_path)
            config = config._merge(yaml_config)
        elif DEFAULT_CONFIG_PATH.exists():
            yaml_config = cls.from_yaml(DEFAULT_CONFIG_PATH)
            config = config._merge(yaml_config)

        return config

    def _merge(self, other: "AppConfig") -> "AppConfig":
        """Merge another config, keeping non-default values from self."""
        merged = self.model_dump()
        other_dict = other.model_dump(exclude_defaults=True)
        merged.update(other_dict)
        return AppConfig(**merged)

    def ensure_dirs(self) -> None:
        """Ensure required directories exist."""
        DEFAULT_CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def load_config(config_path: str | Path | None = None) -> AppConfig:
    """Convenience function to load the full config."""
    return AppConfig.load(config_path)
