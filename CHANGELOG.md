# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-06

### Added
- Initial release of Expense Tracker API
- User registration with email OTP verification
- User login with JWT authentication
- User profile management with profile images
- Password reset functionality with OTP
- Expense creation, reading, updating, and deletion
- Expense filtering by category, date range
- Expense search functionality
- Budget category management
- Budget creation and tracking
- Monthly budget limits
- Budget vs actual expense tracking
- User settings for currency and budget preferences
- Dashboard analytics and summary
- Category-wise expense breakdown
- Comprehensive API documentation
- Postman collection for testing
- Admin panel with Jazzmin integration
- Sample data seeding command
- CORS support for frontend integration
- JWT token refresh functionality

### Features
- **Authentication**: JWT-based authentication with access and refresh tokens
- **Expense Management**: Full CRUD operations for expenses
- **Budget Management**: Create, update, and track budgets
- **Analytics**: Dashboard with expense summaries and breakdowns
- **Customization**: User settings for currency and budget limits
- **Search & Filter**: Advanced search and filtering for expenses
- **Pagination**: Paginated API responses for better performance
- **Error Handling**: Comprehensive error messages and validation

### Security
- Secure password hashing
- JWT token-based authentication
- Email verification for registration
- CORS protection
- SQL injection prevention through ORM

### Documentation
- Comprehensive README.md
- Environment configuration guide
- API endpoint documentation
- Usage examples
- Postman collection

---

## [Unreleased]

### Planned Features
- Recurring expenses
- Expense categorization AI
- Data export (CSV, PDF)
- Multi-currency support with conversion
- Mobile app integration
- Advanced analytics and reporting
- Budget alerts and notifications
- Social sharing features
- Database migration to PostgreSQL
- Docker containerization
- Two-factor authentication
- Expense tagging system
- Budget recommendations
- Spending trends analysis

### In Development
- [ ] Recurring expense scheduling
- [ ] Mobile app (React Native)
- [ ] Cloud storage integration
- [ ] Advanced reporting features

---

## [0.9.0] - 2026-01-15 (Beta)

### Added
- Beta version released for testing
- Core functionality working
- User registration and authentication
- Basic expense tracking

### Known Issues
- Some edge cases in date filtering
- Profile image upload optimization needed

---

## Version History

| Version | Release Date | Status |
|---------|--------------|--------|
| 1.0.0   | 2026-02-06   | Stable |
| 0.9.0   | 2026-01-15   | Archived |

---

## Versioning Policy

We follow [Semantic Versioning](https://semver.org/):

- **MAJOR** version when you make incompatible API changes
- **MINOR** version when you add functionality in a backward-compatible manner
- **PATCH** version when you make backward-compatible bug fixes

---

## How to Report Issues

Found a bug? Please report it:

1. Check existing issues first
2. Provide a clear title and description
3. Include steps to reproduce
4. Specify your environment (Python, Django, OS versions)
5. Attach error messages or logs

---

## How to Suggest Features

Have an idea? We'd love to hear it:

1. Check existing feature requests
2. Provide clear motivation
3. Describe the proposed solution
4. List potential benefits

---

## Contributors

Thanks to everyone who has contributed to this project!

- **Lead Developer**: Rishikesh

---

## Migration Guide

### From 0.9.0 to 1.0.0

1. Back up your database
2. Run migrations: `python manage.py migrate`
3. Update your API integration to use new endpoints
4. Test thoroughly with provided Postman collection

---

## Support

For questions or issues:
- Check the [README.md](README.md)
- Open an issue on GitHub
- Review the [CONTRIBUTING.md](CONTRIBUTING.md) guide

---

Last updated: 2026-02-06
