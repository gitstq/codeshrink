# Contributing to CodeShrink

First off, thank you for considering contributing to CodeShrink! It's people like you that make CodeShrink such a great tool.

## 🌟 Ways to Contribute

- **Report bugs** - Submit issues for any bugs you find
- **Suggest features** - Share your ideas for new features
- **Improve documentation** - Help make our docs clearer
- **Submit pull requests** - Contribute code changes

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- A GitHub account

### Setup Development Environment

1. **Fork the repository**
   ```bash
   # Click the "Fork" button on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/codeshrink.git
   cd codeshrink
   ```

3. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install development dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

5. **Run tests to verify setup**
   ```bash
   pytest
   ```

## 📝 Development Guidelines

### Code Style

We follow PEP 8 and use the following tools:

- **Black** for code formatting
- **isort** for import sorting
- **Ruff** for linting
- **mypy** for type checking

Run these before committing:

```bash
# Format code
black src tests

# Sort imports
isort src tests

# Lint code
ruff check src tests

# Type check
mypy src
```

### Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

Examples:
```
feat: add support for Kotlin language
fix: handle empty files correctly
docs: update installation instructions
refactor: improve compression algorithm performance
```

### Branch Naming

- `feature/feature-name` - New features
- `fix/bug-name` - Bug fixes
- `docs/topic` - Documentation updates
- `refactor/component` - Code refactoring

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Make your changes**
   - Write clean, documented code
   - Add tests for new functionality
   - Update documentation if needed

3. **Run tests and checks**
   ```bash
   pytest
   black --check src tests
   isort --check-only src tests
   ruff check src tests
   mypy src
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add amazing feature"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/my-new-feature
   ```

6. **Open a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=codeshrink --cov-report=html

# Run specific test file
pytest tests/test_compressor.py

# Run specific test
pytest tests/test_compressor.py::TestCodeCompressor::test_compress_python_light_mode
```

### Writing Tests

- Place tests in the `tests/` directory
- Name test files `test_*.py`
- Use descriptive test names
- Cover edge cases

Example:
```python
def test_compress_removes_comments():
    """Test that compression removes single-line comments."""
    code = "# This is a comment\nprint('hello')"
    result = compressor.compress(code, language="python")
    assert "#" not in result.compressed_code
```

## 📚 Documentation

### Building Documentation

```bash
# Install documentation dependencies
pip install -e ".[docs]"

# Build docs
cd docs
make html
```

### Documentation Style

- Use clear, simple language
- Include code examples
- Add type hints to all public APIs
- Write docstrings in Google style

Example:
```python
def compress(self, code: str, language: Optional[str] = None) -> CompressionResult:
    """Compress code according to the configured compression level.
    
    Args:
        code: Source code to compress.
        language: Optional language override. If not provided,
            the language will be auto-detected.
    
    Returns:
        CompressionResult containing the compressed code and statistics.
    
    Raises:
        ValueError: If the code is invalid.
    
    Example:
        >>> compressor = CodeCompressor()
        >>> result = compressor.compress("x = 1", language="python")
        >>> print(result.reduction_percentage)
        10.5
    """
```

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Description** - Clear description of the bug
2. **Steps to reproduce** - Minimal code example
3. **Expected behavior** - What you expected to happen
4. **Actual behavior** - What actually happened
5. **Environment** - Python version, OS, package version

Use the bug report template when creating an issue.

## 💡 Feature Requests

For feature requests, please include:

1. **Description** - Clear description of the feature
2. **Use case** - Why this feature would be useful
3. **Proposed solution** - If you have ideas for implementation
4. **Alternatives** - Other solutions you've considered

## 📋 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive criticism
- Accept responsibility for mistakes

## 🙏 Recognition

Contributors will be:
- Listed in the README
- Mentioned in release notes
- Credited in the CHANGELOG

Thank you for contributing! 🎉
