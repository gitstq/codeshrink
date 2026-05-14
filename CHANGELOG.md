# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-14

### Added
- 🎉 Initial release of CodeShrink
- 🗜️ Four compression levels: Light, Standard, Aggressive, Maximum
- 📊 Accurate token counting using tiktoken
- 🌐 Support for 15+ programming languages
- 📁 Batch directory processing
- 💻 Rich CLI with colorful output
- 📖 Detailed statistics and compression reports
- 🔧 Python API for programmatic usage
- 📝 Type hints and PEP 561 compatibility
- ✅ Comprehensive test suite

### Features
- **Compression Engine**
  - Comment removal for multiple languages
  - Blank line elimination
  - Whitespace normalization
  - Optional docstring preservation

- **CLI Commands**
  - `compress` - Compress single files
  - `batch` - Process entire directories
  - `count` - Count tokens in files
  - `languages` - List supported languages
  - `encodings` - List tokenizer encodings
  - `demo` - Interactive demonstration

- **Language Support**
  - Python (`.py`, `.pyw`, `.pyi`)
  - JavaScript (`.js`, `.mjs`, `.cjs`, `.jsx`)
  - TypeScript (`.ts`, `.tsx`, `.mts`)
  - Java (`.java`)
  - Go (`.go`)
  - Rust (`.rs`)
  - C/C++ (`.c`, `.h`, `.cpp`, `.hpp`)
  - Ruby (`.rb`, `.rake`)
  - PHP (`.php`)
  - Shell (`.sh`, `.bash`, `.zsh`)
  - YAML (`.yaml`, `.yml`)
  - TOML (`.toml`)
  - JSON (`.json`)
  - SQL (`.sql`)
  - HTML (`.html`, `.htm`)
  - CSS (`.css`, `.scss`, `.less`)
  - Markdown (`.md`, `.markdown`)

### Technical Details
- Minimum Python version: 3.8
- Core dependencies: click, rich, tiktoken, pygments
- Optional dependencies for development: pytest, black, isort, mypy, ruff

---

## Future Plans

### [1.1.0] - Planned
- Variable name shortening (optional feature)
- Import statement optimization
- Dead code elimination
- Configuration file support (`.codeshrink.toml`)

### [1.2.0] - Planned
- Custom compression rules
- IDE extensions (VS Code, PyCharm)
- Web interface for compression
- API server mode

### [2.0.0] - Planned
- AI-powered semantic compression
- Multi-file context awareness
- Integration with popular AI coding tools
