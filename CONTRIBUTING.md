# Contributing to AEGIS

Thank you for your interest in contributing to Project AEGIS! This document provides guidelines for approved developers and contributors.

## Getting Started

### Prerequisites

- Node.js 20 LTS or higher
- Docker and Docker Compose
- Git
- PostgreSQL 16 (for local development)
- Redis 7 (for local development)

### Development Environment Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aegis-platform/aegis.git
   cd aegis
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start development services:**
   ```bash
   docker-compose up -d postgres redis mongodb
   ```

5. **Run database migrations:**
   ```bash
   npm run migrate
   ```

6. **Start the development server:**
   ```bash
   npm run dev
   ```

## Code Style

### TypeScript/JavaScript

We use ESLint and Prettier for code formatting:

```bash
# Format code
npm run format

# Lint code
npm run lint

# Fix linting issues
npm run lint:fix
```

### Style Guidelines

- Use TypeScript for all new code
- Follow functional programming principles where possible
- Prefer `const` over `let`, avoid `var`
- Use descriptive variable and function names
- Write self-documenting code; add comments only when necessary
- Maximum line length: 100 characters

## Commit Messages

Follow the Conventional Commits specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(orpheus): add support for cloud resources visualization

- Implemented AWS VPC rendering
- Added EC2 instance nodes
- Created S3 bucket visualization

Closes #123
```

```
fix(ghost): resolve autocomplete crash on empty input

The autocomplete engine would crash when receiving an empty string.
Added input validation to prevent this issue.

Fixes #456
```

## Branch Naming

- Feature branches: `feat/description`
- Bug fixes: `fix/description`
- Documentation: `docs/description`
- Refactoring: `refactor/description`

Example: `feat/orpheus-cloud-visualization`

## Pull Request Process

1. **Create a feature branch** from `main`
2. **Make your changes** following the code style guidelines
3. **Write tests** for new functionality
4. **Update documentation** if needed
5. **Run tests** and ensure they pass:
   ```bash
   npm test
   ```
6. **Submit a pull request** with a clear description
7. **Address review comments** promptly
8. **Squash commits** before merging (if requested)

### Pull Request Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the tests you ran and their results

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added where necessary
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests passing
- [ ] No breaking changes (or documented)
```

## Testing

### Running Tests

```bash
# Run all tests
npm test

# Run unit tests
npm run test:unit

# Run integration tests
npm run test:integration

# Run end-to-end tests
npm run test:e2e

# Watch mode
npm run test:watch

# Coverage report
npm run test:coverage
```

### Writing Tests

- Write tests for all new features
- Maintain test coverage above 80%
- Use descriptive test names
- Follow the AAA pattern: Arrange, Act, Assert

Example:
```typescript
describe('OrpheusMap', () => {
  describe('addNode', () => {
    it('should add a new node to the map', () => {
      // Arrange
      const map = new OrpheusMap();
      const node = { id: 'host-1', ip: '10.10.10.5' };
      
      // Act
      map.addNode(node);
      
      // Assert
      expect(map.nodes.has('host-1')).toBe(true);
      expect(map.nodes.get('host-1')).toEqual(node);
    });
  });
});
```

## Documentation

### Code Documentation

Use JSDoc for functions and classes:

```typescript
/**
 * Adds a new host node to the Orpheus 3D map
 * 
 * @param node - The host node data to add
 * @param options - Optional rendering options
 * @returns The created node ID
 * @throws {ValidationError} If node data is invalid
 * 
 * @example
 * ```typescript
 * const nodeId = orpheus.addNode({
 *   ip: '10.10.10.5',
 *   hostname: 'server-01',
 *   type: 'server'
 * });
 * ```
 */
addNode(node: NodeData, options?: NodeOptions): string {
  // Implementation
}
```

### Markdown Documentation

- Keep documentation up to date with code changes
- Use clear, concise language
- Include code examples where helpful
- Add diagrams for complex concepts

## Tool Integration Guidelines

When integrating a new tool:

1. **Create a tool adapter** in `src/integrations/tools/`
2. **Implement the ToolAdapter interface**
3. **Add output parsers** for tool-specific formats
4. **Register the tool** in the tool registry
5. **Add tests** for the adapter and parsers
6. **Update documentation** with tool details

Example adapter structure:
```typescript
export class NmapAdapter implements ToolAdapter {
  id = 'nmap';
  name = 'Nmap';
  version = '7.94';
  
  async execute(config: ToolConfig): Promise<ToolResult> {
    // Execute the tool
  }
  
  async parse(output: string): Promise<ParsedData> {
    // Parse tool output
  }
}
```

## Security Guidelines

- **Never commit secrets** (API keys, passwords, certificates)
- **Validate all user input** to prevent injection attacks
- **Use parameterized queries** for database operations
- **Sanitize output** to prevent XSS
- **Follow OWASP best practices**
- **Report security vulnerabilities** privately to security@aegis-platform.io

## Performance Guidelines

- **Optimize for 60 FPS** in Orpheus 3D map
- **Use virtual scrolling** for large lists
- **Implement pagination** for API endpoints
- **Cache expensive operations**
- **Profile before optimizing**
- **Test with large datasets** (1000+ hosts)

## UI/UX Guidelines

- **Follow the design system** in `/docs/ui-ux/`
- **Use semantic colors** (primary, success, warning, critical)
- **Ensure accessibility** (keyboard navigation, screen readers)
- **Test on multiple resolutions** (minimum 1920x1080)
- **Smooth animations** (200-300ms duration)
- **Provide loading states** for async operations

## Communication

- **GitHub Issues:** Bug reports and feature requests
- **GitHub Discussions:** Questions and general discussion
- **Slack:** Real-time team communication (for approved contributors)
- **Email:** security@aegis-platform.io for security issues

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors.

### Our Standards

- Be respectful and professional
- Accept constructive criticism gracefully
- Focus on what is best for the project
- Show empathy towards other community members

### Unacceptable Behavior

- Harassment or discriminatory language
- Personal attacks
- Publishing others' private information
- Unethical or illegal activities

### Enforcement

Violations of the code of conduct should be reported to conduct@aegis-platform.io.

## License

By contributing to AEGIS, you agree that your contributions will be licensed under the same proprietary license as the project.

## Questions?

If you have questions about contributing, please:
- Check the documentation in `/docs/`
- Search existing GitHub Issues
- Create a new GitHub Discussion
- Contact the maintainers

Thank you for contributing to AEGIS! 🚀
