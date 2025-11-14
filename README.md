# Python OTP Verification Project

This project contains a Streamlit-based OTP verification login system.

## Files

- **app.py**: Main Streamlit application with OTP verification flow
- **project2.py**: Simple OTP generator utility
- **requirement.txt**: Project dependencies

## Setup

1. Install dependencies:
```bash
python3 -m pip install -r requirement.txt
```

## Running the Application

### Run Streamlit App
```bash
streamlit run app.py
```

### Run Simple OTP Generator
```bash
python3 project2.py
```

## VS Code Configuration

This project includes VS Code configuration files in `.vscode/`:
- **settings.json**: Python interpreter and linting settings
- **launch.json**: Debug configurations for running Python files and Streamlit app
- **extensions.json**: Recommended VS Code extensions

## Features

- User login interface
- OTP generation (6-digit)
- OTP verification with 2 attempts
- OTP regeneration option
- Session state management
