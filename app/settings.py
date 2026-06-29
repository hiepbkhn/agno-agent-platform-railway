"""
App Settings
============

Shared runtime objects for the platform.
"""

from agno.models.nvidia import Nvidia


def default_model() -> Nvidia:
    """Fresh model instance per agent — avoids shared-state footguns."""
    return Nvidia(id="openai/gpt-oss-20b", base_url="https://integrate.api.nvidia.com/v1")
