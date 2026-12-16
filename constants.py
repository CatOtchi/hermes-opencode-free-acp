"""Non-secret release settings; no discovery, network, or filesystem writes."""
from pathlib import Path

from .launcher import resolve_opencode

VERSION = "0.5.0"
PROVIDER = "opencode-free-acp"
DEFAULT_MODEL = "opencode/deepseek-v4.1-flash-free"
VISION_MODEL = "opencode/nemotron-3.5-super-vl-free"
# Explicitly curated free IDs, never arbitrary strings ending in '-free'.
# ACP discovery intersects this list; inference checks live availability again.
FREE_MODELS = (
    DEFAULT_MODEL,
    "opencode/mimo-v2.6-flash-free",
    VISION_MODEL,
    "opencode/nemotron-3.5-lightning-free",
    "opencode/big-pickle",
)
WORKSPACE = Path(__file__).resolve().parent / "workspace"


def opencode_command():
    """Resolve an operator-owned executable, never a model-supplied command."""
    return resolve_opencode()
