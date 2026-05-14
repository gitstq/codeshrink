"""
Core compression engine for CodeShrink.

This module provides the main compression logic with multiple compression levels
and language-aware processing.
"""

from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
import re

from pygments import lex
from pygments.lexers import get_lexer_by_name, guess_lexer_for_filename
from pygments.token import Comment, Token


class CompressionLevel(str, Enum):
    """Compression level presets for different use cases."""
    
    LIGHT = "light"       # Remove only comments and docstrings
    STANDARD = "standard" # Light + remove blank lines and extra whitespace
    AGGRESSIVE = "aggressive"  # Standard + shorten variable names (optional)
    MAXIMUM = "maximum"   # Maximum compression for token-critical scenarios


class CompressionResult:
    """Result of a compression operation."""
    
    def __init__(
        self,
        original_code: str,
        compressed_code: str,
        original_tokens: int,
        compressed_tokens: int,
        language: str,
        level: CompressionLevel,
        removed_elements: Dict[str, int]
    ):
        self.original_code = original_code
        self.compressed_code = compressed_code
        self.original_tokens = original_tokens
        self.compressed_tokens = compressed_tokens
        self.language = language
        self.level = level
        self.removed_elements = removed_elements
    
    @property
    def token_reduction(self) -> int:
        """Number of tokens reduced."""
        return self.original_tokens - self.compressed_tokens
    
    @property
    def reduction_percentage(self) -> float:
        """Percentage of tokens reduced."""
        if self.original_tokens == 0:
            return 0.0
        return (self.token_reduction / self.original_tokens) * 100
    
    @property
    def compression_ratio(self) -> float:
        """Compression ratio (original / compressed)."""
        if self.compressed_tokens == 0:
            return 0.0
        return self.original_tokens / self.compressed_tokens
    
    def to_dict(self) -> Dict:
        """Convert result to dictionary."""
        return {
            "original_tokens": self.original_tokens,
            "compressed_tokens": self.compressed_tokens,
            "token_reduction": self.token_reduction,
            "reduction_percentage": round(self.reduction_percentage, 2),
            "compression_ratio": round(self.compression_ratio, 2),
            "language": self.language,
            "level": self.level.value,
            "removed_elements": self.removed_elements
        }


class CodeCompressor:
    """
    Main compression engine for reducing code token count.
    
    Features:
    - Multiple compression levels
    - Language-aware processing
    - Preserves code semantics
    - Detailed statistics
    """
    
    # Language-specific comment patterns
    COMMENT_PATTERNS = {
        "python": [
            (r'#.*$', re.MULTILINE),           # Single-line comments
            (r'""".*?"""', re.DOTALL),         # Triple-quoted strings (docstrings)
            (r"'''.*?'''", re.DOTALL),         # Triple-quoted strings (docstrings)
        ],
        "javascript": [
            (r'//.*$', re.MULTILINE),          # Single-line comments
            (r'/\*.*?\*/', re.DOTALL),         # Multi-line comments
        ],
        "typescript": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "java": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "go": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "rust": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "c": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "cpp": [
            (r'//.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "ruby": [
            (r'#.*$', re.MULTILINE),
            (r'=begin.*?=end', re.DOTALL),
        ],
        "php": [
            (r'//.*$', re.MULTILINE),
            (r'#.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "shell": [
            (r'#.*$', re.MULTILINE),
        ],
        "yaml": [
            (r'#.*$', re.MULTILINE),
        ],
        "toml": [
            (r'#.*$', re.MULTILINE),
        ],
        "sql": [
            (r'--.*$', re.MULTILINE),
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "html": [
            (r'<!--.*?-->', re.DOTALL),
        ],
        "css": [
            (r'/\*.*?\*/', re.DOTALL),
        ],
        "json": [],  # JSON doesn't have comments
        "markdown": [],  # Markdown comments are HTML
    }
    
    # Default patterns for unknown languages
    DEFAULT_PATTERNS = [
        (r'//.*$', re.MULTILINE),
        (r'#.*$', re.MULTILINE),
        (r'/\*.*?\*/', re.DOTALL),
    ]
    
    def __init__(
        self,
        level: CompressionLevel = CompressionLevel.STANDARD,
        preserve_docstrings: bool = False,
        preserve_type_hints: bool = True,
        preserve_imports: bool = True
    ):
        """
        Initialize the compressor.
        
        Args:
            level: Compression level to use
            preserve_docstrings: Whether to preserve docstrings (for documentation)
            preserve_type_hints: Whether to preserve type hints
            preserve_imports: Whether to preserve import statements
        """
        self.level = level
        self.preserve_docstrings = preserve_docstrings
        self.preserve_type_hints = preserve_type_hints
        self.preserve_imports = preserve_imports
        self._token_counter = None
    
    @property
    def token_counter(self):
        """Lazy load token counter."""
        if self._token_counter is None:
            from .tokenizer import TokenCounter
            self._token_counter = TokenCounter()
        return self._token_counter
    
    def detect_language(self, code: str, filename: Optional[str] = None) -> str:
        """
        Detect the programming language of the code.
        
        Args:
            code: Source code to analyze
            filename: Optional filename for better detection
            
        Returns:
            Detected language name
        """
        if filename:
            try:
                lexer = guess_lexer_for_filename(filename, code)
                return lexer.name.lower()
            except Exception:
                pass
        
        # Try to detect from content
        language_hints = {
            "python": ["def ", "import ", "from ", "class ", "if __name__"],
            "javascript": ["const ", "let ", "var ", "function ", "=>", "export "],
            "typescript": ["interface ", "type ", "enum ", "namespace "],
            "java": ["public class", "private ", "protected ", "package "],
            "go": ["func ", "package ", "import (", "go.mod"],
            "rust": ["fn ", "let mut", "impl ", "pub fn"],
            "ruby": ["def ", "end", "require ", "class "],
            "php": ["<?php", "function ", "namespace "],
        }
        
        for lang, hints in language_hints.items():
            if any(hint in code for hint in hints):
                return lang
        
        return "unknown"
    
    def _remove_comments(
        self,
        code: str,
        language: str
    ) -> Tuple[str, int]:
        """
        Remove comments from code.
        
        Args:
            code: Source code
            language: Programming language
            
        Returns:
            Tuple of (cleaned code, number of comments removed)
        """
        patterns = self.COMMENT_PATTERNS.get(language, self.DEFAULT_PATTERNS)
        
        if self.preserve_docstrings and language == "python":
            # Only remove single-line comments for Python if preserving docstrings
            patterns = [(r'#.*$', re.MULTILINE)]
        
        removed_count = 0
        result = code
        
        for pattern, flags in patterns:
            matches = re.findall(pattern, result, flags)
            removed_count += len(matches)
            result = re.sub(pattern, '', result, flags)
        
        return result, removed_count
    
    def _remove_blank_lines(self, code: str) -> Tuple[str, int]:
        """
        Remove blank lines from code.
        
        Args:
            code: Source code
            
        Returns:
            Tuple of (cleaned code, number of blank lines removed)
        """
        lines = code.split('\n')
        non_blank_lines = []
        removed = 0
        
        for line in lines:
            if line.strip():
                non_blank_lines.append(line)
            else:
                removed += 1
        
        return '\n'.join(non_blank_lines), removed
    
    def _normalize_whitespace(self, code: str) -> str:
        """
        Normalize whitespace in code.
        
        - Remove trailing whitespace
        - Collapse multiple blank lines into single blank line
        - Remove leading whitespace from blank lines
        """
        lines = code.split('\n')
        result = []
        prev_blank = False
        
        for line in lines:
            stripped = line.rstrip()
            
            if not stripped:
                if not prev_blank:
                    result.append('')
                    prev_blank = True
            else:
                result.append(stripped)
                prev_blank = False
        
        return '\n'.join(result)
    
    def _compress_aggressive(self, code: str, language: str) -> str:
        """
        Apply aggressive compression techniques.
        
        - Remove all unnecessary whitespace
        - Compact code structure
        """
        # Normalize all whitespace to single spaces where possible
        result = code
        
        # Remove empty lines completely
        result = re.sub(r'\n\s*\n', '\n', result)
        
        # Remove trailing whitespace
        result = '\n'.join(line.rstrip() for line in result.split('\n'))
        
        return result
    
    def compress(
        self,
        code: str,
        language: Optional[str] = None,
        filename: Optional[str] = None
    ) -> CompressionResult:
        """
        Compress code according to the configured compression level.
        
        Args:
            code: Source code to compress
            language: Optional language override
            filename: Optional filename for language detection
            
        Returns:
            CompressionResult with statistics
        """
        # Detect or use provided language
        lang = language or self.detect_language(code, filename)
        
        # Track removed elements
        removed = {
            "comments": 0,
            "blank_lines": 0,
            "whitespace_chars": 0
        }
        
        # Count original tokens
        original_tokens = self.token_counter.count(code)
        
        result = code
        
        # Apply compression based on level
        if self.level == CompressionLevel.LIGHT:
            # Only remove comments
            result, removed["comments"] = self._remove_comments(result, lang)
        
        elif self.level == CompressionLevel.STANDARD:
            # Remove comments and blank lines
            result, removed["comments"] = self._remove_comments(result, lang)
            result, removed["blank_lines"] = self._remove_blank_lines(result)
            result = self._normalize_whitespace(result)
        
        elif self.level == CompressionLevel.AGGRESSIVE:
            # Standard + more aggressive whitespace handling
            result, removed["comments"] = self._remove_comments(result, lang)
            result, removed["blank_lines"] = self._remove_blank_lines(result)
            result = self._compress_aggressive(result, lang)
        
        elif self.level == CompressionLevel.MAXIMUM:
            # Maximum compression
            result, removed["comments"] = self._remove_comments(result, lang)
            result, removed["blank_lines"] = self._remove_blank_lines(result)
            result = self._compress_aggressive(result, lang)
            # Remove all blank lines
            result = '\n'.join(line for line in result.split('\n') if line.strip())
        
        # Count compressed tokens
        compressed_tokens = self.token_counter.count(result)
        
        return CompressionResult(
            original_code=code,
            compressed_code=result,
            original_tokens=original_tokens,
            compressed_tokens=compressed_tokens,
            language=lang,
            level=self.level,
            removed_elements=removed
        )
    
    def compress_file(
        self,
        filepath: Union[str, Path],
        output_path: Optional[Union[str, Path]] = None
    ) -> CompressionResult:
        """
        Compress a file.
        
        Args:
            filepath: Path to the file to compress
            output_path: Optional output path for compressed file
            
        Returns:
            CompressionResult with statistics
        """
        filepath = Path(filepath)
        
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        code = filepath.read_text(encoding='utf-8')
        result = self.compress(code, filename=str(filepath))
        
        if output_path:
            output_path = Path(output_path)
            output_path.write_text(result.compressed_code, encoding='utf-8')
        
        return result
    
    def compress_directory(
        self,
        dirpath: Union[str, Path],
        output_dir: Optional[Union[str, Path]] = None,
        extensions: Optional[List[str]] = None,
        recursive: bool = True
    ) -> List[CompressionResult]:
        """
        Compress all code files in a directory.
        
        Args:
            dirpath: Directory to process
            output_dir: Optional output directory
            extensions: File extensions to process
            recursive: Whether to process subdirectories
            
        Returns:
            List of CompressionResults
        """
        dirpath = Path(dirpath)
        
        if not dirpath.exists():
            raise FileNotFoundError(f"Directory not found: {dirpath}")
        
        # Default extensions
        if extensions is None:
            extensions = [
                '.py', '.js', '.ts', '.jsx', '.tsx',
                '.java', '.go', '.rs', '.c', '.cpp', '.h',
                '.rb', '.php', '.sh', '.sql', '.html', '.css'
            ]
        
        results = []
        pattern = '**/*' if recursive else '*'
        
        for filepath in dirpath.glob(pattern):
            if filepath.is_file() and filepath.suffix in extensions:
                output_path = None
                if output_dir:
                    output_dir = Path(output_dir)
                    output_path = output_dir / filepath.relative_to(dirpath)
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                
                try:
                    result = self.compress_file(filepath, output_path)
                    results.append(result)
                except Exception as e:
                    # Skip files that can't be processed
                    continue
        
        return results
