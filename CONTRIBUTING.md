# Contributing to Enhanced DHCP Starvation Tool

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## 🚨 Important Notice

This tool is designed for **educational and authorized penetration testing purposes only**. All contributions must maintain this educational focus and include appropriate legal disclaimers.

## 📋 Code of Conduct

By participating in this project, you agree to:

- Use this tool only for legitimate educational and authorized testing purposes
- Respect the privacy and security of others
- Follow responsible disclosure practices
- Maintain the educational nature of the project

## 🛠️ Development Setup

### Prerequisites

- Python 3.7 or higher
- Git
- Root/Administrator privileges for testing

### Installation

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/yourusername/enhanced-dhcp-starvation.git
   cd enhanced-dhcp-starvation
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install in development mode**
   ```bash
   pip install -e .
   ```

## 🔧 Development Guidelines

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add comprehensive docstrings for all functions and classes
- Include type hints where appropriate

### Code Structure

- Keep functions focused and single-purpose
- Use classes for complex functionality
- Separate concerns (network operations, UI, configuration)
- Add proper error handling

### Documentation

- Update README.md for new features
- Add inline comments for complex logic
- Include usage examples
- Document all command-line options

## 🧪 Testing

### Testing Requirements

- Test on isolated networks only
- Use virtual machines or test labs
- Never test on production networks
- Document test scenarios

### Test Categories

1. **Unit Tests**: Test individual functions
2. **Integration Tests**: Test component interactions
3. **Network Tests**: Test network behavior (isolated environment)

### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=enhanced_dhcp_starvation tests/

# Run specific test
python -m pytest tests/test_stealth_features.py
```

## 📝 Submitting Changes

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow code style guidelines
   - Add tests for new functionality
   - Update documentation

3. **Test your changes**
   - Run existing tests
   - Test new functionality
   - Verify no regressions

4. **Commit your changes**
   ```bash
   git commit -m "Add: Brief description of changes"
   ```

5. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

### Commit Message Format

Use descriptive commit messages:

```
Add: New stealth feature for timing obfuscation
Fix: Resolve interface detection issue on macOS
Update: Improve error handling in packet generation
Docs: Add usage examples for advanced features
```

### Pull Request Template

When creating a PR, include:

- **Description**: What changes were made and why
- **Testing**: How the changes were tested
- **Screenshots**: If UI changes were made
- **Breaking Changes**: Any backward compatibility issues
- **Legal Compliance**: Confirmation that changes maintain educational focus

## 🔒 Security Considerations

### Security Guidelines

- Never include hardcoded credentials
- Sanitize all user inputs
- Use secure coding practices
- Validate all network operations

### Vulnerability Reporting

If you discover a security vulnerability:

1. **DO NOT** create a public issue
2. Email the maintainers directly
3. Provide detailed reproduction steps
4. Allow time for response before disclosure

## 📚 Feature Requests

### Feature Categories

We welcome contributions for:

- **Stealth Enhancements**: New evasion techniques
- **Performance Improvements**: Optimizations
- **Platform Support**: Additional OS compatibility
- **Documentation**: Better guides and examples
- **Testing**: Additional test coverage

### Feature Guidelines

- Maintain educational focus
- Include proper legal disclaimers
- Provide clear use cases
- Consider security implications

## 🏷️ Release Process

### Version Numbering

We use semantic versioning (MAJOR.MINOR.PATCH):

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes

### Release Checklist

- [ ] Update version numbers
- [ ] Update CHANGELOG.md
- [ ] Run full test suite
- [ ] Update documentation
- [ ] Create release notes
- [ ] Tag release in Git

## 📞 Getting Help

### Support Channels

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Email**: For security-related concerns

### Response Time

- **Issues**: Within 48 hours
- **Pull Requests**: Within 1 week
- **Security Reports**: Within 24 hours

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:

- CONTRIBUTORS.md file
- Release notes
- Project documentation

Thank you for contributing to the security education community!

---

**Remember: Always use this tool responsibly and only on authorized networks.**
