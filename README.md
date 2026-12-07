![tests](https://github.com/MomenMM/playwright-qa-suite/actions/workflows/ci.yml/badge.svg)

# playwright-qa-suite

End-to-end UI tests for the PlayWithWeb QA sandbox, written in Python with pytest and Playwright.

## What it covers

| Test | Checks |
| --- | --- |
| `test_qa_homepage.py` | The QA homepage loads and its main elements render |
| `test_qa_signin.py` | A valid user can sign in |
| `test_qa_wrongpass.py` | An invalid password is rejected |
| `test_L3-TC05.py` | Products reorder correctly when sorted by price, low to high |

## Stack

- Python 3.12
- pytest 9.2
- Playwright with Chromium
- GitHub Actions for CI

## Running locally

```bash
git clone https://github.com/MomenMM/playwright-qa-suite.git
cd playwright-qa-suite

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install --with-deps chromium

pytest
```

## Continuous integration (CI)

Every push and pull request runs the full suite on GitHub Actions: a fresh `ubuntu-latest` machine, Python 3.12, dependencies restored from cache, Chromium installed, then `pytest`. A red run blocks the change.

## Target

The public QA sandbox at [playwithweb.com/qa](https://playwithweb.com/qa/).
