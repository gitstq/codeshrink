"""
Token counting utilities for CodeShrink.

Uses tiktoken for accurate token counting across different LLM tokenizers.
"""

from typing import Dict, Optional, Union
from pathlib import Path

try:
    import tiktoken
    TIKTOKEN_AVAILABLE = True
except ImportError:
    TIKTOKEN_AVAILABLE = False


class TokenCounter:
    """
    Token counter for code and text.
    
    Supports multiple tokenizer encodings used by popular LLMs.
    """
    
    # Available encodings
    ENCODINGS = {
        "cl100k_base": "GPT-4, GPT-4-turbo, GPT-3.5-turbo, text-embedding-ada-002",
        "p50k_base": "GPT-3 (davinci), text-davinci-002, text-davinci-003",
        "r50k_base": "GPT-3 (ada, babbage, curie)",
        "o200k_base": "GPT-4o, GPT-4o-mini",
    }
    
    DEFAULT_ENCODING = "cl100k_base"
    
    def __init__(self, encoding_name: str = DEFAULT_ENCODING):
        """
        Initialize the token counter.
        
        Args:
            encoding_name: Name of the tiktoken encoding to use
        """
        self.encoding_name = encoding_name
        self._encoding = None
        
        if not TIKTOKEN_AVAILABLE:
            # Fall back to simple word-based estimation
            self._use_fallback = True
        else:
            self._use_fallback = False
    
    @property
    def encoding(self):
        """Lazy load the encoding."""
        if self._encoding is None and not self._use_fallback:
            try:
                self._encoding = tiktoken.get_encoding(self.encoding_name)
            except Exception:
                self._use_fallback = True
        return self._encoding
    
    def count(self, text: str) -> int:
        """
        Count the number of tokens in text.
        
        Args:
            text: Text to count tokens for
            
        Returns:
            Number of tokens
        """
        if self._use_fallback:
            # Simple estimation: ~4 characters per token on average
            return len(text) // 4 + 1
        
        try:
            return len(self.encoding.encode(text))
        except Exception:
            # Fallback to estimation
            return len(text) // 4 + 1
    
    def count_file(self, filepath: Union[str, Path]) -> int:
        """
        Count tokens in a file.
        
        Args:
            filepath: Path to the file
            
        Returns:
            Number of tokens
        """
        filepath = Path(filepath)
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        text = filepath.read_text(encoding='utf-8')
        return self.count(text)
    
    def get_stats(self, text: str) -> Dict:
        """
        Get detailed token statistics.
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with token statistics
        """
        token_count = self.count(text)
        char_count = len(text)
        word_count = len(text.split())
        line_count = len(text.splitlines())
        
        return {
            "tokens": token_count,
            "characters": char_count,
            "words": word_count,
            "lines": line_count,
            "chars_per_token": round(char_count / max(token_count, 1), 2),
            "tokens_per_line": round(token_count / max(line_count, 1), 2),
        }
    
    def compare(self, original: str, compressed: str) -> Dict:
        """
        Compare token counts between original and compressed text.
        
        Args:
            original: Original text
            compressed: Compressed text
            
        Returns:
            Dictionary with comparison statistics
        """
        original_tokens = self.count(original)
        compressed_tokens = self.count(compressed)
        
        reduction = original_tokens - compressed_tokens
        percentage = (reduction / max(original_tokens, 1)) * 100
        
        return {
            "original_tokens": original_tokens,
            "compressed_tokens": compressed_tokens,
            "token_reduction": reduction,
            "reduction_percentage": round(percentage, 2),
            "compression_ratio": round(original_tokens / max(compressed_tokens, 1), 2),
        }
    
    @classmethod
    def list_encodings(cls) -> Dict[str, str]:
        """
        List available encodings and their descriptions.
        
        Returns:
            Dictionary of encoding names and descriptions
        """
        return cls.ENCODINGS.copy()
