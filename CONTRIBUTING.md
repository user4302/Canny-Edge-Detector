# Contributing to Canny Edge Detector

Thank you for your interest in contributing to this project! This document provides guidelines for contributing to the Canny Edge Detector implementation.

## Getting Started

1. Fork the repository on GitLab
2. Clone your fork locally:
   ```bash
   git clone https://gitlab.com/[your-username]/canny-edge-detector.git
   cd canny-edge-detector
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install numpy scipy matplotlib jupyter
   ```

## Development Guidelines

### Code Style

- Follow PEP 8 Python style guidelines
- Use descriptive variable and function names
- Add docstrings to all public functions and classes
- Keep lines under 100 characters when possible

### Testing

- Test your changes with the provided Jupyter notebooks
- Ensure all existing functionality continues to work
- Add new examples to demonstrate your features if applicable

### Commit Messages

Use clear, descriptive commit messages:
- `feat: Add new edge detection parameter`
- `fix: Resolve gradient calculation issue`
- `docs: Update README with new examples`
- `refactor: Optimize Gaussian kernel computation`

## Submitting Changes

1. Create a new branch for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. Make your changes and test thoroughly
3. Commit your changes with descriptive messages
4. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
5. Open a Merge Request on GitLab

## Communication

**Important**: For all communication regarding contributions, please use GitLab Issues:
- Questions: https://gitlab.com/user4302_Projects/coding/python/university/iit/canny-edge-detector/-/issues
- Merge Requests: https://gitlab.com/user4302_Projects/coding/python/university/iit/canny-edge-detector/-/merge_requests

No email or direct messaging support is available.

## Types of Contributions

We welcome the following types of contributions:

- **Bug fixes**: Report and fix issues with the algorithm implementation
- **Feature enhancements**: Add new parameters or optimization techniques
- **Documentation**: Improve README, add examples, or create tutorials
- **Performance**: Optimize computation speed or memory usage
- **Testing**: Add comprehensive test cases and validation

## Review Process

All submissions go through review:
1. Automated checks (if any)
2. Code review by maintainers
3. Testing with provided examples
4. Merge into main branch

Thank you for contributing!
