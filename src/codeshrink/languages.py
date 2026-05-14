"""
Language-specific handlers for CodeShrink.

Provides language-aware processing for different programming languages.
"""

from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
import re


class LanguageHandler:
    """
    Language-specific code processing utilities.
    
    Handles language detection, extension mapping, and language-specific
    compression rules.
    """
    
    # Extension to language mapping
    EXTENSION_MAP: Dict[str, str] = {
        # Python
        ".py": "python",
        ".pyw": "python",
        ".pyi": "python",
        
        # JavaScript/TypeScript
        ".js": "javascript",
        ".mjs": "javascript",
        ".cjs": "javascript",
        ".jsx": "javascript",
        ".ts": "typescript",
        ".tsx": "typescript",
        ".mts": "typescript",
        
        # Java
        ".java": "java",
        
        # Go
        ".go": "go",
        
        # Rust
        ".rs": "rust",
        
        # C/C++
        ".c": "c",
        ".h": "c",
        ".cpp": "cpp",
        ".hpp": "cpp",
        ".cc": "cpp",
        ".cxx": "cpp",
        
        # Ruby
        ".rb": "ruby",
        ".rake": "ruby",
        
        # PHP
        ".php": "php",
        
        # Shell
        ".sh": "shell",
        ".bash": "shell",
        ".zsh": "shell",
        
        # Config/Data
        ".yaml": "yaml",
        ".yml": "yaml",
        ".toml": "toml",
        ".json": "json",
        ".sql": "sql",
        
        # Web
        ".html": "html",
        ".htm": "html",
        ".css": "css",
        ".scss": "css",
        ".less": "css",
        
        # Markdown
        ".md": "markdown",
        ".markdown": "markdown",
    }
    
    # Languages that support docstrings
    DOCSTRING_LANGUAGES: Set[str] = {"python"}
    
    # Languages that use significant indentation
    INDENTATION_LANGUAGES: Set[str] = {"python", "yaml"}
    
    # Languages that require semicolons
    SEMICOLON_LANGUAGES: Set[str] = {"java", "c", "cpp", "javascript", "typescript"}
    
    @classmethod
    def get_language(cls, filepath: Path) -> str:
        """
        Get language from file extension.
        
        Args:
            filepath: Path to the file
            
        Returns:
            Language name or 'unknown'
        """
        return cls.EXTENSION_MAP.get(filepath.suffix.lower(), "unknown")
    
    @classmethod
    def get_extensions(cls, language: str) -> List[str]:
        """
        Get file extensions for a language.
        
        Args:
            language: Language name
            
        Returns:
            List of file extensions
        """
        extensions = []
        for ext, lang in cls.EXTENSION_MAP.items():
            if lang == language:
                extensions.append(ext)
        return extensions
    
    @classmethod
    def supports_docstrings(cls, language: str) -> bool:
        """Check if language supports docstrings."""
        return language in cls.DOCSTRING_LANGUAGES
    
    @classmethod
    def uses_significant_indentation(cls, language: str) -> bool:
        """Check if language uses significant indentation."""
        return language in cls.INDENTATION_LANGUAGES
    
    @classmethod
    def requires_semicolons(cls, language: str) -> bool:
        """Check if language requires semicolons."""
        return language in cls.SEMICOLON_LANGUAGES
    
    @classmethod
    def is_supported(cls, language: str) -> bool:
        """Check if language is supported."""
        return language in set(cls.EXTENSION_MAP.values())
    
    @classmethod
    def list_supported_languages(cls) -> List[str]:
        """List all supported languages."""
        return sorted(set(cls.EXTENSION_MAP.values()))
    
    @classmethod
    def get_import_patterns(cls, language: str) -> List[Tuple[str, int]]:
        """
        Get import statement patterns for a language.
        
        Args:
            language: Language name
            
        Returns:
            List of (pattern, flags) tuples
        """
        patterns = {
            "python": [
                (r'^import\s+.*$', re.MULTILINE),
                (r'^from\s+\S+\s+import\s+.*$', re.MULTILINE),
            ],
            "javascript": [
                (r'^import\s+.*?;?\s*$', re.MULTILINE),
                (r'^const\s+\S+\s*=\s*require\s*\(.*?\)\s*;?\s*$', re.MULTILINE),
                (r'^export\s+.*?;?\s*$', re.MULTILINE),
            ],
            "typescript": [
                (r'^import\s+.*?;?\s*$', re.MULTILINE),
                (r'^export\s+.*?;?\s*$', re.MULTILINE),
            ],
            "java": [
                (r'^import\s+.*?;\s*$', re.MULTILINE),
                (r'^package\s+.*?;\s*$', re.MULTILINE),
            ],
            "go": [
                (r'^import\s*\(.*?\)', re.DOTALL),
                (r'^import\s+.*$', re.MULTILINE),
            ],
            "rust": [
                (r'^use\s+.*?;\s*$', re.MULTILINE),
            ],
            "ruby": [
                (r'^require\s+[\'"].*?[\'"]\s*$', re.MULTILINE),
                (r'^require_relative\s+[\'"].*?[\'"]\s*$', re.MULTILINE),
            ],
            "php": [
                (r'^use\s+.*?;\s*$', re.MULTILINE),
                (r'^require(_once)?\s+.*?;\s*$', re.MULTILINE),
                (r'^include(_once)?\s+.*?;\s*$', re.MULTILINE),
            ],
        }
        
        return patterns.get(language, [])
    
    @classmethod
    def get_function_patterns(cls, language: str) -> List[Tuple[str, int]]:
        """
        Get function definition patterns for a language.
        
        Args:
            language: Language name
            
        Returns:
            List of (pattern, flags) tuples
        """
        patterns = {
            "python": [
                (r'^def\s+\w+\s*\([^)]*\)\s*:', re.MULTILINE),
                (r'^async\s+def\s+\w+\s*\([^)]*\)\s*:', re.MULTILINE),
            ],
            "javascript": [
                (r'function\s+\w+\s*\([^)]*\)\s*\{', re.MULTILINE),
                (r'const\s+\w+\s*=\s*(?:async\s+)?\([^)]*\)\s*=>', re.MULTILINE),
                (r'(?:async\s+)?function\s*\*?\s*\w+\s*\([^)]*\)', re.MULTILINE),
            ],
            "typescript": [
                (r'function\s+\w+\s*<[^>]*>\s*\([^)]*\)\s*:\s*\w+\s*\{', re.MULTILINE),
                (r'const\s+\w+\s*=\s*(?:async\s+)?\([^)]*\)\s*:\s*\w+\s*=>', re.MULTILINE),
            ],
            "java": [
                (r'(?:public|private|protected)?\s*(?:static\s+)?(?:\w+\s+)+\w+\s*\([^)]*\)\s*(?:throws\s+\w+)?\s*\{', re.MULTILINE),
            ],
            "go": [
                (r'func\s+(?:\([^)]+\)\s*)?\w+\s*\([^)]*\)\s*(?:\([^)]*\))?\s*\{', re.MULTILINE),
            ],
            "rust": [
                (r'(?:pub\s+)?fn\s+\w+\s*(?:<[^>]*>)?\s*\([^)]*\)\s*(?:->\s*\w+)?\s*\{', re.MULTILINE),
            ],
        }
        
        return patterns.get(language, [])
    
    @classmethod
    def get_class_patterns(cls, language: str) -> List[Tuple[str, int]]:
        """
        Get class definition patterns for a language.
        
        Args:
            language: Language name
            
        Returns:
            List of (pattern, flags) tuples
        """
        patterns = {
            "python": [
                (r'^class\s+\w+(?:\s*\([^)]*\))?\s*:', re.MULTILINE),
            ],
            "javascript": [
                (r'class\s+\w+(?:\s+extends\s+\w+)?\s*\{', re.MULTILINE),
            ],
            "typescript": [
                (r'class\s+\w+(?:\s*<[^>]*>)?(?:\s+extends\s+\w+)?(?:\s+implements\s+[\w,\s]+)?\s*\{', re.MULTILINE),
            ],
            "java": [
                (r'(?:public|private|protected)?\s*(?:abstract\s+)?class\s+\w+(?:\s+extends\s+\w+)?(?:\s+implements\s+[\w,\s]+)?\s*\{', re.MULTILINE),
            ],
            "go": [
                (r'type\s+\w+\s+struct\s*\{', re.MULTILINE),
            ],
            "rust": [
                (r'(?:pub\s+)?struct\s+\w+(?:<[^>]*>)?\s*\{', re.MULTILINE),
            ],
        }
        
        return patterns.get(language, [])
