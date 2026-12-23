"""Voice-file driven drafting from a bounded research brief."""

from .core import draft_from_example, draft_from_files, draft_text, load_json_file

__version__ = "0.1.0"

__all__ = ["__version__", "draft_from_example", "draft_from_files", "draft_text", "load_json_file"]
