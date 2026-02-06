# Contributing to Expense Tracker API

Thank you for your interest in contributing to the Expense Tracker API! This document provides guidelines and instructions for contributing.

## Code of Conduct

Please be respectful and constructive in all interactions with other contributors and maintainers.

## Getting Started

1. **Fork the repository**
   - Click the "Fork" button on the GitHub repository page

2. **Clone your fork**
   ```bash
   git clone https://github.com/your-username/expense-tracker-api.git
   cd expense-tracker-api
   ```

3. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/original-owner/expense-tracker-api.git
   ```

4. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

5. **Install development dependencies**
   ```bash
   pip install -r requirements.txt
   pip install pytest pytest-django black flake8 isort
   ```

6. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Setting Up

1. Copy `.env.example` to `.env` and configure your settings
2. Run migrations: `python manage.py migrate`
3. Create a superuser: `python manage.py createsuperuser`
4. Run the development server: `python manage.py runserver`

### Code Style

- Follow PEP 8 guidelines
- Use `black` for code formatting:
  ```bash
  black .
  ```
- Use `isort` for import sorting:
  ```bash
  isort .
  ```
- Run `flake8` for linting:
  ```bash
  flake8 .
  ```

### Writing Code

- Write clean, readable code
- Add comments for complex logic
- Follow Django and DRF best practices
- Use meaningful variable and function names
- Keep functions small and focused

### Testing

- Write tests for new features
- Run tests before submitting a pull request:
  ```bash
  python manage.py test
  ```
- Ensure all tests pass
- Aim for high test coverage

### Git Workflow

1. **Keep your branch updated**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "Add feature: description of changes"
   ```

3. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create a Pull Request**
   - Go to GitHub and create a pull request
   - Fill in the PR template with details about your changes
   - Reference related issues

## Pull Request Guidelines

- **Title**: Clear and descriptive (e.g., "Add email verification for registration")
- **Description**: Explain what problem it solves and how
- **Related Issues**: Link to any related issues
- **Testing**: Describe how you tested the changes
- **Screenshots**: Include if UI-related

### Example PR Template:

```markdown
## Description
Brief description of the changes

## Related Issue
Fixes #123

## Type of change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## How has this been tested?
Describe the testing steps and environment

## Checklist:
- [ ] My code follows the code style
- [ ] I have performed a self-review
- [ ] I have commented complex code
- [ ] I have updated the documentation
- [ ] My changes generate no new warnings
- [ ] Tests pass locally
```

## Reporting Bugs

When reporting a bug, please include:

1. **Title**: Clear summary of the issue
2. **Description**: Detailed description of the problem
3. **Steps to Reproduce**: Clear steps to reproduce the issue
4. **Expected Behavior**: What should happen
5. **Actual Behavior**: What actually happens
6. **Environment**: 
   - Python version
   - Django version
   - Operating system
7. **Logs**: Include error messages or logs

### Example Bug Report:

```markdown
## Description
[Clear and concise description of the issue]

## Steps to Reproduce
1. Register a new user with email X
2. Try to verify OTP
3. [Continue with steps...]

## Expected Behavior
[What should happen]

## Actual Behavior
[What actually happens]

## Error Message
[Include full error message if available]

## Environment
- Python: 3.10
- Django: 5.0
- OS: Windows 11

## Additional Context
[Any other relevant information]
```

## Feature Requests

To request a feature:

1. **Title**: Clear, concise title
2. **Motivation**: Explain why this feature would be useful
3. **Proposed Solution**: Describe how it should work
4. **Alternatives**: Describe alternative approaches

### Example Feature Request:

```markdown
## Motivation
[Describe why this feature would be valuable]

## Proposed Solution
[Describe the feature and how it should work]

## Benefits
[List the benefits of this feature]

## Alternative Approaches
[Describe alternative solutions or approaches]
```

## Documentation

- Update README.md for significant changes
- Add docstrings to new functions and classes
- Use Google-style docstrings:
  ```python
  def my_function(param1, param2):
      """Brief description of the function.
      
      Longer description if needed.
      
      Args:
          param1: Description of param1
          param2: Description of param2
          
      Returns:
          Description of return value
          
      Raises:
          ValueError: When something is wrong
      """
  ```

## Commit Messages

Write clear commit messages:

- Use imperative mood ("add feature" not "added feature")
- First line should be 50 characters or less
- Reference issues if applicable: `Fixes #123`
- Add detailed explanation in body if needed

### Good Commit Messages:

```
Add email verification for user registration

- Implement OTP generation and verification
- Add email sending functionality
- Update user registration endpoint
```

## Updating Documentation

- Update README.md if changing user-facing features
- Update API documentation in comments
- Keep examples up-to-date
- Document new environment variables

## Code Review Process

1. Maintainers will review your PR
2. Provide feedback or request changes if needed
3. Update your code based on feedback
4. Once approved, your PR will be merged

## Questions or Need Help?

- Open an issue with your question
- Tag it as `question` or `help wanted`
- Provide context about what you're trying to do

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to make Expense Tracker API better! 🎉
