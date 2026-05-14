"""
Tests for CodeShrink token counting functionality.
"""

import pytest
from codeshrink.tokenizer import TokenCounter


class TestTokenCounter:
    """Test cases for TokenCounter class."""
    
    @pytest.fixture
    def counter(self):
        """Create a default token counter instance."""
        return TokenCounter()
    
    def test_count_simple_text(self, counter):
        """Test counting tokens in simple text."""
        text = "Hello, world!"
        count = counter.count(text)
        
        assert count > 0
        assert isinstance(count, int)
    
    def test_count_code(self, counter):
        """Test counting tokens in code."""
        code = '''
def hello_world():
    print("Hello, World!")
    return True
'''
        count = counter.count(code)
        
        assert count > 0
    
    def test_count_empty_string(self, counter):
        """Test counting tokens in empty string."""
        count = counter.count("")
        
        assert count == 0
    
    def test_get_stats(self, counter):
        """Test getting token statistics."""
        text = "Hello, world! This is a test."
        stats = counter.get_stats(text)
        
        assert "tokens" in stats
        assert "characters" in stats
        assert "words" in stats
        assert "lines" in stats
        assert "chars_per_token" in stats
        assert "tokens_per_line" in stats
    
    def test_compare(self, counter):
        """Test comparing token counts."""
        original = "This is a longer piece of text with many tokens."
        compressed = "Short text."
        
        comparison = counter.compare(original, compressed)
        
        assert comparison["original_tokens"] > comparison["compressed_tokens"]
        assert comparison["token_reduction"] > 0
        assert comparison["reduction_percentage"] > 0
        assert comparison["compression_ratio"] > 1.0
    
    def test_list_encodings(self):
        """Test listing available encodings."""
        encodings = TokenCounter.list_encodings()
        
        assert isinstance(encodings, dict)
        assert "cl100k_base" in encodings
        assert "p50k_base" in encodings
    
    def test_different_encodings(self):
        """Test using different encodings."""
        text = "Hello, world!"
        
        counter_cl100k = TokenCounter(encoding_name="cl100k_base")
        count_cl100k = counter_cl100k.count(text)
        
        assert count_cl100k > 0
    
    def test_multiline_text(self, counter):
        """Test counting tokens in multiline text."""
        text = """
Line 1
Line 2
Line 3
"""
        count = counter.count(text)
        
        assert count > 0
    
    def test_code_with_special_chars(self, counter):
        """Test counting tokens in code with special characters."""
        code = '''
def func():
    return {"key": "value", "num": 123}
'''
        count = counter.count(code)
        
        assert count > 0
