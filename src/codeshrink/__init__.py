"""
🗜️ CodeShrink - Intelligent Code Compression CLI Tool

Reduce token usage before sending code to LLMs.
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"

from codeshrink.compressor import CodeCompressor, CompressionLevel
from codeshrink.tokenizer import TokenCounter
from codeshrink.languages import LanguageHandler

__all__ = [
    "CodeCompressor",
    "CompressionLevel",
    "TokenCounter",
    "LanguageHandler",
    "__version__",
]
