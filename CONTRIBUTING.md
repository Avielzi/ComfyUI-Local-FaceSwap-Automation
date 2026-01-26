# Contributing to ComfyUI Local Face Swap Automation

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please be respectful and constructive in all interactions.

## How to Contribute

### Reporting Bugs

If you find a bug, please:

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear title describing the bug
   - Detailed description of the problem
   - Steps to reproduce
   - Expected behavior
   - Actual behavior
   - System information (Windows version, Python version, GPU model)
   - Error messages or logs

### Suggesting Features

To suggest a feature:

1. **Check existing issues** to see if it's already been suggested
2. **Create a new issue** with:
   - Clear title describing the feature
   - Detailed description of the use case
   - Why this feature would be useful
   - Possible implementation approach (optional)

### Submitting Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/your-feature-name`)
3. **Make your changes** with clear, descriptive commits
4. **Test thoroughly** before submitting
5. **Submit a pull request** with:
   - Clear title and description
   - Reference to related issues
   - Explanation of changes
   - Testing performed

## Development Guidelines

### Code Style

- **PowerShell**: Follow Microsoft PowerShell best practices
  - Use descriptive variable names
  - Include comments for complex logic
  - Use proper error handling (try/catch)
  - Follow naming conventions (PascalCase for functions, camelCase for variables)

- **Batch**: Follow Windows batch scripting best practices
  - Use clear variable names
  - Include REM comments
  - Proper error checking (if errorlevel)
  - Consistent formatting

### Documentation

- Update README files when adding features
- Add comments to code explaining complex logic
- Update CHANGELOG.md with your changes
- Include examples for new features

### Testing

- Test scripts on Windows 10/11
- Test with different Python versions (3.10, 3.11, 3.12)
- Test with and without GPU
- Test error scenarios
- Document any limitations

### Commit Messages

Use clear, descriptive commit messages:

```
feat: Add support for custom model sources
fix: Resolve venv activation issue on Windows 11
docs: Update installation instructions
chore: Update dependencies
```

## Areas for Contribution

### High Priority

- Bug fixes
- Documentation improvements
- Error handling enhancements
- Performance optimizations

### Medium Priority

- Additional language support
- Extended troubleshooting guides
- Community workflows
- Test coverage improvements

### Lower Priority

- UI enhancements
- Advanced features
- Experimental optimizations

## Getting Help

- **Issues**: Use GitHub Issues for questions and bug reports
- **Discussions**: Use GitHub Discussions for general questions
- **Documentation**: Check [docs/](docs/) for detailed information

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in:
- CHANGELOG.md
- GitHub contributors page
- Project README (for significant contributions)

Thank you for helping make this project better!

---

Last updated: January 26, 2026
