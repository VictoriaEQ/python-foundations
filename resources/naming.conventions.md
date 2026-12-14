
# Naming Conventions and Identifier Styles

Naming conventions are standardized practices used to define how identifiers are named in source code, directories, files, and software projects. Consistent naming improves code readability, maintainability, and collaboration across development teams.

## 1. Common Naming Conventions

### 1.1. snake_case

Words are written in lowercase and separated by underscores (`_`).

**Examples:**

```python
user_name
network_interface
calculate_total()
```

**Common usage:**

- Variables
- Functions
- Methods
- Python module names
- Python file names

**Python standard:** PEP 8 recommends `snake_case` for functions and variables.

### 1.2. PascalCase (UpperCamelCase)

Each word begins with an uppercase letter, including the first word. No separators are used.

**Examples:**

```python
UserAccount
NetworkInterface
SecurityAnalyzer
```

**Common usage:**

- Class names
- Exception classes
- Type names

**Python standard:** PEP 8 recommends `PascalCase` for class names.

### 1.3. camelCase (lowerCamelCase)

The first word begins with a lowercase letter. Subsequent words begin with uppercase letters. No separators are used.

**Examples:**

```javascript
userName
networkInterface
calculateTotal()
```

**Common usage:**

- JavaScript and Java variables
- JavaScript and Java methods
- Identifiers in programming languages that adopt this convention

**Python note:** `camelCase` is not the conventional naming style for Python functions or variables.

### 1.4. kebab-case

Words are written in lowercase and separated by hyphens (`-`).

**Examples:**

```text
python-foundations
network-monitoring
data-structures
```

**Common usage:**

- GitHub repository names
- Directory names
- Documentation file names
- URLs and web-related identifiers

**Python note:** Hyphens cannot be used in standard Python identifiers because the hyphen character is interpreted as a subtraction operator.

### 1.5. UPPER_SNAKE_CASE (SCREAMING_SNAKE_CASE)

Words are written in uppercase and separated by underscores (`_`).

**Examples:**

```python
MAX_RETRIES
DEFAULT_TIMEOUT
API_BASE_URL
```

**Common usage:**

- Constants
- Configuration values
- Environment-related constants

**Python standard:** PEP 8 recommends uppercase names with underscores for constants.

### 1.6. flatcase

All characters are written in lowercase, without spaces or separators.

**Examples:**

```text
python
netwatch
securitytools
```

**Common usage:**

- Short project names
- Product names
- Some repository names
- Compact identifiers

## 2. Naming Conventions in Python (PEP 8)

PEP 8 is the official Python Style Guide. It establishes recommendations for writing consistent and readable Python code.

| Element    | Recommended convention | Example                |
| ---------- | ---------------------- | ---------------------- |
| Variables  | snake_case             | `user_name`          |
| Functions  | snake_case             | `get_network_info()` |
| Methods    | snake_case             | `calculate_total()`  |
| Classes    | PascalCase             | `NetworkAnalyzer`    |
| Exceptions | PascalCase             | `ConnectionError`    |
| Constants  | UPPER_SNAKE_CASE       | `MAX_CONNECTIONS`    |
| Modules    | snake_case             | `network_utils.py`   |
| Packages   | lowercase              | `networktools`       |

## 3. Naming Conventions in a GitHub Project

Naming conventions can also be applied to repository organization and project documentation.

| Element               | Recommended convention           | Example                             |
| --------------------- | -------------------------------- | ----------------------------------- |
| Repository names      | kebab-case                       | `python-foundations`              |
| Directory names       | kebab-case                       | `data-structures`                 |
| Markdown files        | kebab-case or conventional names | `lecture-notes.md`, `README.md` |
| Python files          | snake_case                       | `network_scanner.py`              |
| Project/product names | Brand-specific capitalization    | `NetWatch`                        |

## 4. Important Considerations

- Consistency is more important than mixing multiple naming styles without a clear reason.
- Naming conventions may vary between programming languages and development ecosystems.
- Python developers should follow PEP 8 unless a project establishes a different convention.
- Identifiers should be descriptive and meaningful rather than excessively abbreviated.
- Repository and directory naming conventions should be distinguished from programming language identifier conventions.

## 5. References

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Python Documentation – Lexical Analysis](https://docs.python.org/3/reference/lexical_analysis.html)
