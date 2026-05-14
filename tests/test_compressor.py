"""
Tests for CodeShrink compression functionality.
"""

import pytest
from codeshrink.compressor import CodeCompressor, CompressionLevel


class TestCodeCompressor:
    """Test cases for CodeCompressor class."""
    
    @pytest.fixture
    def compressor(self):
        """Create a default compressor instance."""
        return CodeCompressor(level=CompressionLevel.STANDARD)
    
    @pytest.fixture
    def sample_python_code(self):
        """Sample Python code for testing."""
        return '''
"""
This is a docstring.
It should be removed in light mode.
"""

# This is a comment
def hello_world():
    """A function docstring."""
    # Another comment
    print("Hello, World!")
    
    # Blank line above
    
    return True

# End of file
'''
    
    @pytest.fixture
    def sample_javascript_code(self):
        """Sample JavaScript code for testing."""
        return '''
/**
 * This is a JSDoc comment.
 * @param {string} name - The name
 */
function greet(name) {
    // Single line comment
    console.log("Hello, " + name);
    
    /* Multi-line
       comment */
    return true;
}
'''
    
    def test_compress_python_light_mode(self, sample_python_code):
        """Test light compression removes comments."""
        compressor = CodeCompressor(level=CompressionLevel.LIGHT)
        result = compressor.compress(sample_python_code, language="python")
        
        assert result.compressed_tokens < result.original_tokens
        assert result.language == "python"
        assert result.level == CompressionLevel.LIGHT
        assert result.removed_elements["comments"] > 0
    
    def test_compress_python_standard_mode(self, sample_python_code):
        """Test standard compression removes comments and blank lines."""
        compressor = CodeCompressor(level=CompressionLevel.STANDARD)
        result = compressor.compress(sample_python_code, language="python")
        
        assert result.compressed_tokens < result.original_tokens
        assert result.removed_elements["comments"] > 0
        assert result.removed_elements["blank_lines"] > 0
    
    def test_compress_javascript(self, sample_javascript_code):
        """Test JavaScript compression."""
        compressor = CodeCompressor(level=CompressionLevel.STANDARD)
        result = compressor.compress(sample_javascript_code, language="javascript")
        
        assert result.compressed_tokens < result.original_tokens
        assert result.language == "javascript"
    
    def test_detect_language_python(self, compressor, sample_python_code):
        """Test Python language detection."""
        language = compressor.detect_language(sample_python_code)
        assert language == "python"
    
    def test_detect_language_javascript(self, compressor, sample_javascript_code):
        """Test JavaScript language detection."""
        language = compressor.detect_language(sample_javascript_code)
        assert language == "javascript"
    
    def test_compression_result_properties(self, sample_python_code):
        """Test CompressionResult properties."""
        compressor = CodeCompressor(level=CompressionLevel.STANDARD)
        result = compressor.compress(sample_python_code, language="python")
        
        assert result.token_reduction > 0
        assert result.reduction_percentage > 0
        assert result.compression_ratio > 1.0
    
    def test_compression_result_to_dict(self, sample_python_code):
        """Test CompressionResult.to_dict() method."""
        compressor = CodeCompressor(level=CompressionLevel.STANDARD)
        result = compressor.compress(sample_python_code, language="python")
        
        data = result.to_dict()
        
        assert "original_tokens" in data
        assert "compressed_tokens" in data
        assert "token_reduction" in data
        assert "reduction_percentage" in data
        assert "compression_ratio" in data
        assert "language" in data
        assert "level" in data
        assert "removed_elements" in data
    
    def test_aggressive_compression(self, sample_python_code):
        """Test aggressive compression level."""
        compressor = CodeCompressor(level=CompressionLevel.AGGRESSIVE)
        result = compressor.compress(sample_python_code, language="python")
        
        # Aggressive should compress more than standard
        standard_compressor = CodeCompressor(level=CompressionLevel.STANDARD)
        standard_result = standard_compressor.compress(sample_python_code, language="python")
        
        assert result.compressed_tokens <= standard_result.compressed_tokens
    
    def test_maximum_compression(self, sample_python_code):
        """Test maximum compression level."""
        compressor = CodeCompressor(level=CompressionLevel.MAXIMUM)
        result = compressor.compress(sample_python_code, language="python")
        
        # Maximum should give the most compression
        assert result.compressed_tokens < result.original_tokens
    
    def test_preserve_docstrings(self, sample_python_code):
        """Test preserving docstrings option."""
        compressor = CodeCompressor(
            level=CompressionLevel.LIGHT,
            preserve_docstrings=True
        )
        result = compressor.compress(sample_python_code, language="python")
        
        # Docstrings should be preserved
        assert '"""' in result.compressed_code or "'''" in result.compressed_code
    
    def test_empty_code(self, compressor):
        """Test compressing empty code."""
        result = compressor.compress("", language="python")
        
        assert result.original_tokens == 0
        assert result.compressed_tokens == 0
    
    def test_code_without_comments(self, compressor):
        """Test code that has no comments."""
        code = "def hello():\n    print('Hello')"
        result = compressor.compress(code, language="python")
        
        # Should still work, just no comments removed
        assert result.removed_elements["comments"] == 0


class TestCompressionLevel:
    """Test cases for CompressionLevel enum."""
    
    def test_level_values(self):
        """Test compression level enum values."""
        assert CompressionLevel.LIGHT.value == "light"
        assert CompressionLevel.STANDARD.value == "standard"
        assert CompressionLevel.AGGRESSIVE.value == "aggressive"
        assert CompressionLevel.MAXIMUM.value == "maximum"
    
    def test_level_from_string(self):
        """Test creating compression level from string."""
        assert CompressionLevel("light") == CompressionLevel.LIGHT
        assert CompressionLevel("standard") == CompressionLevel.STANDARD
