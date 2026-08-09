# AI-Powered Coding Guide

This guide explains step-by-step how to:

- create a GitHub repository
- set it up in Visual Studio Code
- clone the repository to your computer
- use AI tools like GitHub Copilot and Claude Code
- create a Python file and write simple code
- commit and push code to GitHub

> This guide is written for students and includes all essential details. If you miss anything, this page includes the full workflow.

## 1. Prerequisites

Before getting started, make sure you have:

1. A computer with internet access.
2. A GitHub account (`https://github.com`).
3. Git installed locally.
4. Visual Studio Code installed.
5. A GitHub Copilot account or access to Claude Code if available.
6. Basic familiarity with files, folders, and terminals/command prompt.

### Install Git

- macOS: `brew install git` or download from `https://git-scm.com/downloads`
- Windows: download installer from `https://git-scm.com/downloads`
- Linux: use your package manager, for example `sudo apt install git`

### Install VS Code

- Download and install from `https://code.visualstudio.com`

### Install GitHub Copilot and AI extensions

1. Open VS Code.
2. Open the Extensions view with `Ctrl+Shift+X` (Windows/Linux) or `Cmd+Shift+X` (macOS).
3. Search for `GitHub Copilot` and install it.
4. If you have access to Claude Code, install the relevant Claude extension or browser integration.
5. Sign in to GitHub Copilot using your GitHub account when prompted.

## 2. Create a new GitHub repository

1. Go to `https://github.com` and sign in.
2. Click the `+` icon in the top-right corner, then choose `New repository`.
3. Enter a repository name, for example `AI_Powered_Coding_1`.
4. Optionally add a description.
5. Choose `Public` or `Private` depending on your course requirements.
6. Check `Add a README file` if you want GitHub to create one automatically.
7. Click `Create repository`.

### Notes for students

- The repository URL will look like `https://github.com/your-username/AI_Powered_Coding_1.git`.
- Keep this URL handy because you will use it when cloning.

## 3. Set up the repository in Visual Studio Code

### Option A: Use VS Code to open the folder after cloning

1. Open Visual Studio Code.
2. Choose `File` → `Open Folder...` (or `Open...` on macOS).
3. Select the folder where you want to store the project.

### Option B: Clone the repository directly from VS Code

1. Open VS Code.
2. Open the Command Palette with `Ctrl+Shift+P` or `Cmd+Shift+P`.
3. Type `Git: Clone` and select it.
4. Paste the repository URL from GitHub.
5. Choose a local folder to store the repository.
6. When VS Code asks, click `Open` to open the new project.

## 4. Clone the GitHub repository using Git

Use the terminal if you prefer a command-line workflow.

### Open a terminal

- macOS: open Terminal.
- Windows: open Command Prompt or PowerShell.
- VS Code: open the integrated terminal with `Ctrl+`` or `Cmd+``.

### Run the clone command

```bash
cd /path/to/your/projects/folder
git clone https://github.com/your-username/AI_Powered_Coding_1.git
cd AI_Powered_Coding_1
```

### Verify the repository

```bash
git status
```

If you see `On branch main` and no changes, the clone was successful.

## 5. Use GitHub Copilot and Claude Code to write code

### Open the project in VS Code

If VS Code is not already open in the project folder, open it now.

### Create a new Python file

1. In the Explorer panel, click the `New File` icon.
2. Name the file `calculator.py`.
3. Save the file inside the repository folder.

### Write a simple Python program

1. Start typing a comment or function definition like:

```python
def calculate(expression: str) -> float:
    """Evaluate a simple arithmetic expression."""
```

2. GitHub Copilot may suggest code automatically.
3. Accept suggestions by pressing `Tab` or `Right Arrow` when the suggestion matches what you want.
4. You can also ask Claude Code by opening its chat or prompt box in VS Code and requesting code generation.

### Example code for `calculator.py`

```python
def calculate(expression: str) -> float:
    """Evaluate a simple arithmetic expression.

    Supports +, -, *, /, parentheses, and floating-point numbers.
    """
    try:
        allowed_chars = "0123456789.+-*/() "
        if not all(char in allowed_chars for char in expression):
            raise ValueError("Expression contains invalid characters.")

        result = eval(expression, {"__builtins__": None}, {})
        return float(result)
    except ZeroDivisionError:
        raise ValueError("Division by zero is not allowed.")
    except Exception as exc:
        raise ValueError(f"Invalid arithmetic expression: {exc}") from exc


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python calculator.py '<expression>'")
        print("Example: python calculator.py '3 + 5 * (2 - 1)'")
        sys.exit(1)

    expression = sys.argv[1]
    try:
        answer = calculate(expression)
        print(answer)
    except ValueError as err:
        print(f"Error: {err}")
        sys.exit(1)
```

### Tips for using AI tools

- Write a short prompt inside the file or chat tool describing what you want.
- Accept suggestions for complete code blocks or function bodies.
- Edit the generated code to make it your own.
- If a suggestion is wrong, delete it and ask the AI for another version.

### AI prompt examples for each step

Use these prompts with GitHub Copilot, Claude Code, or any AI coding assistant.

- "Create a Python file named `calculator.py` that evaluates arithmetic expressions with +, -, *, /, parentheses, and floating-point numbers."
- "Write a Python function `calculate(expression)` that validates allowed characters and safely evaluates the expression."
- "Add a command-line interface to `calculator.py` so it can run from the terminal and display error messages for invalid input."
- "Show me a README section that explains how to run `calculator.py` with example commands."
- "Generate Git commands to add, commit, and push `calculator.py` and `README.md` to GitHub."
- "If I miss a step in the workflow, list the full steps from cloning the repository to pushing code."
- "Create a troubleshooting section for common Git and VS Code issues during AI-assisted coding."

### Prompts to ask the AI if you miss anything

If you feel you missed a step, ask the AI assistant:

- "Did I miss any steps to set up the repository in VS Code?"
- "What else do I need to do before pushing my changes to GitHub?"
- "Can you verify the full workflow for creating a Python file, writing code, committing, and pushing it?"
- "Show me any additional files or configuration I should add for this project."
- "Explain the complete process again from repository creation to code push, including AI tool usage."

## 6. Run the Python file

### Using VS Code terminal

```bash
python calculator.py "3 + 4 * 2"
```

### Expected output

```text
11.0
```

### If you have multiple Python versions

Use `python3` if needed:

```bash
python3 calculator.py "8 / 2"
```

## 7. Save and push your code to GitHub

### Check the repository status

```bash
git status
```

### Stage your changes

```bash
git add calculator.py README.md
```

### Commit your changes

```bash
git commit -m "Add calculator.py and student guide README"
```

### Push to GitHub

```bash
git push origin main
```

### Confirm the push

- Go to your GitHub repository in a browser.
- Refresh the page.
- You should see the new files and commit message.

## 8. What to do if something goes wrong

### Common issues

- `git: command not found`
  - Install Git and restart the terminal.

- Authentication error when pushing
  - Use GitHub CLI authentication or set up SSH keys.
  - In VS Code, sign in to GitHub when prompted.

- AI tool suggestions do not appear
  - Check that the extension is installed and signed in.
  - Restart VS Code if needed.

### Helpful commands

- `git status` — see file changes.
- `git diff` — inspect changes before committing.
- `git log --oneline` — view recent commits.
- `git remote -v` — verify the remote repository URL.

## 9. Extra teaching notes

### Why use GitHub and Git?

- GitHub stores your code online.
- Git tracks changes and lets you save work with commits.
- Pushing to GitHub makes your code available from anywhere.

### Why use AI tools like GitHub Copilot / Claude Code?

- They help you write code faster.
- They offer suggestions based on your existing code.
- They are learning tools, not replacements: always check the generated code.

### Good habits

- Commit small, meaningful changes.
- Write clear commit messages.
- Use a README to explain your project.
- Test your code before committing.

## 10. Summary checklist for students

- [ ] Create GitHub account
- [ ] Create new GitHub repository
- [ ] Install Git and VS Code
- [ ] Install Copilot / Claude extensions
- [ ] Clone the repository locally
- [ ] Create `calculator.py`
- [ ] Write code with AI assistance
- [ ] Run and test the code
- [ ] Add, commit, and push changes

---

If you need more examples or want to practice with another Python file, add a new file like `hello.py` or `math_test.py` and repeat the workflow.
